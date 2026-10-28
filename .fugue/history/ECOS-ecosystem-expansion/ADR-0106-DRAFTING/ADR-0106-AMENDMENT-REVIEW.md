# ADR-0106 Amendment Review

**ADR:** ADR-0106 Chord Query Surfaces & Collection Semantics
**Artefact Reviewed:** `docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md`
**Review Basis:** `ADR-0106-DRAFTING/ADR-0106-DRAFT-REVIEW.md` (verdict: PASS WITH AMENDMENTS)
**Amendment Commission:** ADR-0106 Amendment Commission (authority direction: apply A-1 through A-10)
**Date:** 2026-10-28
**Status of ADR at Review:** Draft
**Review Type:** Post-amendment verification and ratification-readiness assessment

---

# 1. Executive Summary

The ADR-0106 amendment set A-1 through A-10 has been applied to the live draft. All ten amendments are present, none are partially applied, and no contradictory text remains.

The five ratification-material amendments (A-1 estate and earlier-baseline relationships, A-2 traversal determinism qualification, A-3 determinism composition and replay safety, A-4 runtime-first evaluation posture, A-5 ADR-0099 vocabulary reconciliation) are all present as dedicated body sections. The five clarification amendments (A-6 handoff completeness, A-7 addenda harmonisation, A-8 Topic 6 SU OQ disposition, A-9 collection-view guard, A-10 Blocks-field clarification) are all present.

**Observed:** The amended ADR preserves the draft-review architecture without redesign. The central boundary — Meaning owned elsewhere, Expression owned here — is intact. The `Status: Draft` header is unchanged. No README changes were made. No commits were created.

**Verdict: PASS**

---

# 2. Amendments Applied

Verification method: direct grep and line-range reads of the live ADR file (now 1,542 lines, up from 1,280 pre-amendment).

| Amendment | Classification | Status | Location |
|---|---|---|---|
| A-1 | Ratification-Material | Present | §19B (L740), §19C (L772) |
| A-2 | Ratification-Material | Present | NR-4 rewrite (L205–213), §8.4 Traversal Models (L418–455) |
| A-3 | Ratification-Material | Present | §19D Determinism Composition And Replay Safety (L796–820) |
| A-4 | Ratification-Material | Present | §6A Runtime-First Surface Evaluation (L320–343) |
| A-5 | Ratification-Material | Present | §14.4 Vocabulary Reconciliation (L639–650) |
| A-6 | Clarification | Present | §11A Accepted Handoffs From ADR-0102 And ADR-0103 (L527–556) |
| A-7 | Clarification | Present | §24 Informational Appendices (L1011–1015), ADDENDUM-A note (L1059), ADDENDUM-B §6 rewrite (L1332–1347), ADDENDUM-C sourcing note (L1422) |
| A-8 | Clarification | Present | §22A Topic 6 Shared Understanding Open Question Disposition (L949–970) |
| A-9 | Clarification | Present | §13.2 Membership expansion (L599–612) |
| A-10 | Clarification | Present | Header Blocks-field note (L18) |

**Result: 10 / 10 Present. Zero Missing. Zero Partial Applications. Zero Contradictions.**

## 2.1 Amendment Content Verification

### A-1 — Estate And Earlier-Baseline Relationships (Present)

**Observed:** §19B records relationships for ADR-0005, ADR-0006, ADR-0007, ADR-0010, ADR-0011, ADR-0012, ADR-0013, ADR-0018, ADR-0019, ADR-0020, ADR-0021, ADR-0022, ADR-0048 and ADR-0054. Each relationship is classified Consumed or Clarified, following the ADR-0103/0104/0105 A-1 precedent. Two relationships are Clarified (ADR-0019 Registry Trust Model, ADR-0048 Federation Trust Model), each with a one-line justification; the remainder are Consumed.

**Observed:** §19C Consumption-Inventory Guardrail acknowledges six estate surface groups with direct code references: registry query CLI surfaces (`cli/main.py`; `cli/registry_loader.py RegistryLoader.query()`), RegistryLoader query surfaces with sorted deterministic output, distributed registry listing surfaces (`distributed/endpoints/registry.py`), registry inspection surfaces (`cli/registry_inspector.py`), identity-keyed runtime surfaces (`execution/runtime_registry.py`; `execution/hub.py`), and the query-vs-mutate RBAC distinction (`distributed/endpoints/rbac.py`). The guardrail records the deterministic-output precedents, the absence of a canonical query grammar, and the absence of a canonical operator model as observed estate facts, and acknowledges the trait-shaped versus identity-keyed asymmetry as migration pressure that is not resolved by this ADR.

**Observed:** No implementation authority is granted over any estate surface. The guardrail states explicitly: consumed, not redefined, current implementation untouched.

### A-2 — Traversal Determinism Qualification (Present)

**Observed:** NR-4 has been replaced. The former absolute requirement ("Traversal semantics SHALL be deterministic.") is gone — verified by grep, zero matches. The replacement reads: "Deterministic ordered traversal SHALL be available and SHALL be used where ordering matters." with "Unordered traversal remains a legitimate, distinct model (§8.4)" and "Traversal determinism is a property of the ordered model. It is not a prohibition on the unordered model."

**Observed:** New §8.4 Traversal Models records `All()` as the unordered traversal model and `AllInOrder()` as the ordered traversal model; both models legitimate, both accepted inputs, neither mandated. The ordering-source rule ("Ordering shall use stable identity components consistent with ADR-0100 and ADR-0101") is present. `AllInOrder()` evaluates using a defined ordering policy — explicit if supplied, runtime ordering policy otherwise. Ordering policies are recorded as runtime, deployment and configuration concerns; ADR-0106 does not ratify specific ordering policies.

**Observed:** The non-equivalence set is recorded: ordered traversal is not frozen results, not replay, not historical reconstruction. "Query definitions may be frozen. Collections are not frozen by virtue of ordered traversal."

### A-3 — Determinism Composition And Replay Safety (Present)

**Observed:** §19D records that query, traversal, aggregation and operator evaluation all consume recorded inputs, frozen at point of consumption. Replay identity remains ADR-0096-owned; Frozen Selection ownership remains ADR-0104-owned; trust replay posture remains ADR-0105-owned. "ADR-0106 introduces no alternate replay logic." Query definitions are replay-relevant artefacts; replay of query evaluation remains a new evaluation and is not historical result reconstruction. The section follows the compositional pattern of ADR-0104 and ADR-0105 §18B.

### A-4 — Runtime-First Evaluation Posture (Present)

**Observed:** §6A records the Topic 6 authority determination: future query-surface capabilities shall be evaluated in the order Runtime Only → Existing Chord Extension → New Chord Syntax. The A/B/C classification requirement is present. "ADR-0106 adopts no Chord syntax. ADR-0106 ratifies no Chord grammar extensions. Future syntax adoption requires separate authority disposition."

### A-5 — ADR-0099 Vocabulary Reconciliation (Present)

**Observed:** §14.4 records that language-level filtering expressions express ADR-0099 Filtering; ADR-0106 does not create a second Filtering concept; Filtering ownership remains ADR-0103 while expression ownership remains ADR-0106. The Discovery relationship is recorded (ADR-0099 Discovery includes query surfaces; ADR-0106 owns expression, not discovery mechanisms). The vocabulary-entry rule records that Collection, Traversal, Aggregation, Operator, Grammar and Query Surface enter the resolution vocabulary through ADR-0106, consistent with ADR-0099 binding rule 3.

### A-6 — Handoff Completeness (Present)

**Observed:** §11A records the accepted handoffs from ADR-0102 (BC-4 exclusive routing of Query Syntax, Chord Grammar, Query Operators, Collection Syntax; trait-filter query and operator syntax routing; ADR-0102 §19 language-surface permission) and from ADR-0103 (grammar ownership routing; §16 language-surface exposure). In both cases ADR-0106 accepts ownership of expression only; predecessor concept ownership is explicitly retained.

### A-7 — Addenda Harmonisation (Present)

**Observed:** New §24 Informational Appendices marks ADDENDUM-A, ADDENDUM-B and ADDENDUM-C as informational appendices that record accepted inputs and routed concerns, do not extend ADR-0106 ownership beyond the body, and are governed by the body in case of divergence. ADDENDUM-A carries the inclusivity note ("These entries include expression concerns derived from the body ownership set (§4). In case of divergence, the ADR body governs."). ADDENDUM-B §6 now routes deferred questions through "the ADR's Open Questions (OQ-1 through OQ-7) or future authority decisions, not by ratification of this addendum" — the previous "expected to be resolved by ADR-0106" phrasing is fully replaced (verified by grep, zero matches). ADDENDUM-C carries the sourcing note attributing programme-derived handoffs to the commission record, commission acceptance record and programme record.

### A-8 — Topic 6 Shared-Understanding OQ Disposition (Present)

**Observed:** §22A explicitly dispositions all five SU open questions. SU OQ-1 (runtime type), SU OQ-2 (minimum API) and SU OQ-3 (persistence) are routed outside ADR-0106 language ownership to ADR-0104 runtime estate concerns. SU OQ-4 is tracked by ADR-0106 OQ-1 (canonical grammar) with adoption requiring separate authority disposition (§6A). SU OQ-5 is a forward concern, recorded not adopted, subject to future authority disposition.

### A-9 — Collection View Guard (Present)

**Observed:** §13.2 now records: "Collections do not create architectural objects. Queries do not create architectural objects. Collections are expressive views over existing concepts. Membership semantics govern expression. Membership semantics do not govern existence." This satisfies the amendment intent in full.

### A-10 — Blocks-Field Clarification (Present)

**Observed:** The header Blocks-field note (L18) records that ADR-0106 is the final planned ADR in the Plugin Architecture Programme; the Blocks field referencing the Plugin Architecture Open Questions Review is intentional; and the blocked artefact is a programme review activity, not a successor ADR.

---

# 3. Review Objectives Validation

Validated against the amendment commission's success criteria.

## 3.1 Meaning ≠ Expression Preserved

**Observed:** Preserved. §13.2 (A-9) states collections do not create architectural objects and membership semantics govern expression, not existence. §14.4 (A-5) states Filtering ownership remains ADR-0103 while expression ownership remains ADR-0106. §11A (A-6) accepts expression ownership only, explicitly retaining predecessor concept ownership for Capabilities/Traits (ADR-0102) and Resources (ADR-0103). NR-1 is unchanged: architectural concepts remain owned by their governing ADRs.

## 3.2 Predecessor Ownership Preserved

**Observed:** Preserved. No amendment changes ownership of any predecessor concept. §19B records ADR-0005–0054 relationships without transferring ownership. §19C explicitly grants no implementation authority over estate surfaces.

## 3.3 ADR-0096 Composition Preserved

**Observed:** Preserved. §19D (A-3): replay identity remains ADR-0096-owned; ADR-0106 introduces no alternate replay logic. §8.4 (A-2): ordered traversal is not replay and is not historical reconstruction.

## 3.4 ADR-0105 Composition Preserved

**Observed:** Preserved. §19D: trust replay posture remains ADR-0105-owned. §12 (unchanged) consumes trust, governance and provenance concepts as query surfaces only. §19B records ADR-0019 and ADR-0048 as Clarified by ADR-0105, with ADR-0106 consuming the clarified posture and owning language-level access only.

## 3.5 ADR-0100 A5 Preserved

**Observed:** Preserved. §8.4 ordering-source rule requires stable identity components consistent with ADR-0100 and ADR-0101. No amendment touches canonical-identity language.

## 3.6 Runtime-First Posture Preserved

**Observed:** Preserved and strengthened. §6A (A-4) records the runtime-first evaluation order and the A/B/C classification requirement, and explicitly states that ADR-0106 adopts no Chord syntax and ratifies no grammar extensions.

## 3.7 Query-Freezing Without Result-Freezing Preserved

**Observed:** Preserved. §8.4 (A-2): "Query definitions may be frozen. Collections are not frozen by virtue of ordered traversal." §19D (A-3): replay of query evaluation is a new evaluation, not historical result reconstruction.

---

# 4. Structural Verification

| Check | Result |
|---|---|
| No duplicate sections | Confirmed. Each inserted section (§6A, §8.4, §11A, §14.4, §19B, §19C, §19D, §22A, §24) appears exactly once. |
| Section numbering valid | Confirmed. §6A follows §6.3 and precedes §7; §8.4 follows §8.3; §11A follows §11 and precedes §12; §14.4 follows §14.3 and precedes §15; §19B–19D follow §19A and precede §20; §22A follows §22 OQ-7 and precedes §23; §24 follows §23 and closes the body before ADDENDUM-A. |
| Cross-references valid | Confirmed. NR-4 references §8.4 (L213→L418); §22A references OQ-1 and §6A; §24 references the three addenda. |
| Open Questions coherent | Confirmed. OQ-1 through OQ-7 unchanged; §22A routes SU OQ-1/2/3 outward and tracks SU OQ-4 against OQ-1 without modifying the OQ set. |
| Heading structure coherent | Confirmed. Body retains plain-text headings with U+2011 non-breaking hyphens in ADR tokens (verified by byte inspection of inserted lines, e.g. §11A.1 L529); addenda retain markdown headings with regular hyphens. Inserted body text matches body style; inserted addenda text matches addenda style. |
| Residual contradiction check | Confirmed clean. Old NR-4 absolute wording: zero matches. ADDENDUM-B "expected to be resolved by ADR-0106": zero matches. No other absolute traversal-determinism language remains; remaining "deterministic" usages (L428 AllInOrder deterministic ordering, L718 composition requirement, L778 estate fact) are consistent with the amended posture. |
| Status header | Confirmed. Single `Status: Draft` in the body (L4). Addenda retain their own `Status: Informational` markers, unchanged. |

---

# 5. Remaining Concerns

All remaining concerns are non-blocking and were already acknowledged during the draft review. None was required to be resolved by the amendment set.

1. **Migration pressure acknowledged, not resolved (Recommended / Inferred).** The trait-shaped versus identity-keyed asymmetry between existing estate query surfaces (§19C) remains an implementation-era concern. ADR-0106 correctly records it as migration pressure without resolving it. Resolution belongs to implementation sequencing, not to this ADR.

2. **Ordering policy unspecified (Recommended).** §8.4 deliberately does not ratify specific ordering policies; this is the correct posture per the amendment commission and Topic 6. A future runtime/deployment decision must supply the default ordering policy. This is a runtime concern, not an ADR gap.

3. **SU OQ-1/2/3 deferred to ADR-0104 runtime estate concerns (Observed).** Correctly dispositioned in §22A as outside language ownership. These remain open at programme level and are expected to be collected by the Plugin Architecture Open Questions Review.

4. **Canonical grammar and operator semantics remain open questions (Observed).** OQ-1 (canonical grammar) and OQ-2 (operator semantics) remain open in §22, correctly so: ADR-0106 owns expression architecture but ratifies no concrete syntax or grammar (§6A). This is consistent with the runtime-first posture and requires no further amendment.

None of these concerns constitutes a ratification blocker.

---

# 6. Boundary Confirmation

| Boundary | Status | Evidence |
|---|---|---|
| ADR-0101 (Identity, Manifest, Distribution, Registration) | Preserved | NR-1 unchanged; §15 Relationship To ADR-0101 unchanged; no amendment touches identity ownership. A-2 ordering rule consumes ADR-0100/0101 identity components without redefining them. |
| ADR-0102 (Capability, Trait, Matching, Dependencies) | Preserved | §11A.1 (A-6): ADR-0106 accepts expression ownership only; ADR-0102 retains concept ownership. BC-4 handoff recorded, not redefined. |
| ADR-0103 (Resource, Observation, Filtering, Freshness, Federation) | Preserved | §11A.2 (A-6): ADR-0103 retains ownership of Resource, Observation, Filtering, Freshness and Federation. §14.4 (A-5): Filtering ownership remains ADR-0103; no second Filtering concept created. |
| ADR-0104 (Candidate, Candidate Set, Selection, Resolution, Admission, Failure Behaviour, Scheduling) | Preserved | §7.3 Collection Is Not Candidate Set unchanged; §19D (A-3) Frozen Selection ownership remains ADR-0104-owned; §22A (A-8) routes SU OQ-1/2/3 to ADR-0104 runtime estate concerns. |
| ADR-0105 (Provenance, Trust, Integrity, Governance Consequences) | Preserved | §12 consumes trust/governance/provenance as query surfaces only; §19D trust replay posture remains ADR-0105-owned; §19B ADR-0019/ADR-0048 Clarified by ADR-0105. |
| ADR-0106 scope (Language, Query Surfaces, Grammar, Operators, Collection Semantics) | Contained | No amendment expands ownership beyond expression. §24 confirms addenda do not extend ownership beyond the body. |
| ADR-0096 composition | Preserved | §19D: replay identity remains ADR-0096-owned; no alternate replay logic introduced. |
| ADR-0099 vocabulary | Preserved | §14.4 (A-5) aligns filtering expressions and vocabulary entry with ADR-0099 binding rule 3. |
| ADR-0100 A5 | Preserved | §8.4 ordering-source rule anchored to ADR-0100/0101 stable identity components. |
| ADR-0006 (Compatibility) | Preserved | §19B: Compatibility remains ADR-0006-owned; compatibility state may be expressible, compatibility is not redefined. |

---

# 7. Ratification Readiness Assessment

**Verdict: PASS**

**Observed:** All ten accepted amendments (A-1 through A-10) are present in the live draft, fully applied, with zero missing, zero partial applications and zero contradictions. Structural integrity is intact: no duplicate sections, valid numbering, valid cross-references, coherent open questions and consistent heading/hyphen style. All boundaries confirmed preserved. The success criteria set by the amendment commission are all met.

**Observed:** The ADR remains `Status: Draft`. No ratification has occurred. No README changes were made. No commits were created. These remain reserved for the ratification package and authority act per programme lifecycle.

**Recommended:** ADR-0106 is ready for ratification package preparation, following the ADR-0101 through ADR-0105 precedent.

---

# 8. Discipline Record

- Amendments applied by executor per authority direction; no architecture redesigned; no scope expanded.
- No successor ADRs created; no new ownership introduced; no predecessor ownership modified.
- No ratification performed; no status change; no README update; no commits.
- This review is the only artefact produced in this cycle beyond the amended ADR.