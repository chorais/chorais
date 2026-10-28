# ADR-0106 Draft Review
# Chord Query Surfaces & Collection Semantics

**Review status:** COMPLETE
**Verdict:** PASS WITH AMENDMENTS
**Reviewed:** 2026-10-28
**Reviewer:** Executor review under ADR-0106 Draft Review Commission
**Artefact reviewed:** docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md (live working-tree draft, 1,280 lines)

---

# 0. Preconditions Verification

| Condition | Result | Evidence |
|---|---|---|
| ADR exists and readable | Confirmed (Observed) | docs/adr/ADR-0106-chord-query-surfaces-collection-semantics.md, 15,867 bytes, 1,280 lines |
| Draft was manually added | Confirmed (Observed) | File is untracked (`??`) at HEAD `3d33833`; no commit history contains it |
| Reviewed artefact is the live draft | Confirmed (Observed) | Working-tree copy read in full; matches the file on disk |
| Only one ADR-0106 exists | Confirmed (Observed) | Repository-wide `*0106*` search returns only this ADR plus the ADR-0106-DRAFTING history directory (acceptance record) |

Scope note (Observed): `.fugue/history/ECOS-ecosystem-expansion/ADR-0105-DRAFTING/ADR-0105-DRAFT-REVIEW.md` shows a post-commit modification in the working tree. This is outside ADR-0106 review scope, was not examined as review input, and was left untouched.

All conditions pass. Review proceeds.

---

# 1. Executive Summary

ADR-0106 successfully establishes the final architectural dimension of the Plugin Architecture Programme: **expression over concepts owned elsewhere**. The draft's central boundary — **Meaning is owned elsewhere; Expression is owned here** — is stated, reinforced by normative requirements, positions, rejected alternatives, and per-predecessor relationship sections, and is consistent throughout the body and all three addenda.

Observed strengths:

- The four mandated separations are explicit: Collection ≠ Candidate Set, Traversal ≠ Selection, Query ≠ Resolution, Filtering ≠ Resource Filtering (§3 L128–144; P-1…P-4 L242–272), plus Grammar ≠ Vocabulary (P-5, §14.3) and Grammar ≠ Architecture (P-5).
- Handoffs from ADR-0104 (§11) and ADR-0105 (§12) are accepted with correct citations; ADR-0104 §7.5's anticipated-not-ratified interface posture and §20 ownership grant were verified against the ratified text (ADR-0104 L505–548, L1225–1237).
- The illustrative-syntax guard (§3A L146–152) matches the ADR-0104 §3A convention and the Topic 6 SU determination that no language syntax is adopted.
- OQ-1…OQ-7 correctly defer canonical grammar, operator set, evaluation model, and optimisation — consistent with the SU runtime-first preference and with D2 Topic 6 finding that query-expression grammar does not exist in the estate.

Identified gaps (recommended amendments A-1…A-10, below): the draft has **no estate or earlier-baseline relationship section** (a ratification-material requirement established by the ADR-0103 A-1, ADR-0104 A-1 and ADR-0105 A-1 precedent); traversal determinism (NR-4) is stated absolutely and conflicts with the SU's legitimate unordered-fan-out (`All()`) model absent qualification; the determinism-composition and replay-safety posture is thinner than the ratified baseline pattern (ADR-0105 §18B); the SU runtime-first preference order and A/B/C classification requirement are not recorded; the ADR-0099 `Filtering`/`Discovery` vocabulary relationship is not reconciled; and routed handoffs from ADR-0102 (BC-4, §19) and ADR-0103 (§16) are not recorded alongside the ADR-0104/0105 handoffs.

No architectural redesign is required. The core architecture is sound. Verdict: **PASS WITH AMENDMENTS**.

---

# 2. Strengths

## 2.1 The Meaning ≠ Expression boundary is successfully established

Observed. The boundary appears in the problem statement (§3 L108–126: "A common expression model without redefining…"), the decision (§4 L173–188: "ADR‑0106 owns… ADR‑0106 does not own: The concepts being queried"), NR-1 (L191–197), NR-7 (L221–233), §6.3 (L310–312: "Concept ownership remains unchanged regardless of query access"), §13.2 (L484–488: "ADR‑0106 does not create members"), §13.3 (L490–499: projection determines "What information is exposed… not: What exists"), §23 (L745–747), ADDENDUM-A §4 (L851–876, with explicit allow/deny examples) and the ADDENDUM-A §5 ownership matrix (L880–936). This is the strongest-consistency boundary in the six-ADR series.

## 2.2 Position set mirrors ratified separations without drift

Observed. P-1…P-5 (L242–279) restate, from the expression side, the separations ratified by ADR-0104 (Candidate Set ≠ Selection; ADR-0104 review AP positions) and ADR-0103 (Filtering ownership). RA-1…RA-8 (L632–679) reject exactly the collapses the commission's expected-rejection pattern demands, including RA-8 ("Query ownership implies concept ownership") which is the precise inversion of the ADR's central boundary.

## 2.3 Handoff acceptance is real, not gestural

Observed. §11.1 (L422–431) cites ADR-0104 §7.5 by section number; that section was verified in the ratified text (L505–548) to record the eight anticipated candidate-set operations and two traversal semantics as anticipated-not-ratified, with "Query and language-level surfaces remain owned by ADR-0106 (§20)". §12.1–12.3 (L451–467) accept the three ADR-0105 query-surface routings; these match AD-ADR-0105-RATIFICATION-01 §7 successor routing and the ADR-0105 successor-relationship record. §12 correctly states "ADR‑0105 remains owner of trust/governance/provenance" in each case.

## 2.4 Deferral posture is consistent with estate reality

Observed. OQ-1…OQ-7 (L681–722) defer canonical grammar, operator set, traversal representation, aggregation standardisation, projection model, distributed evaluation composition, and collection optimisation. This matches: (a) the SU's runtime-first preference (SU §11.1) and rejection of assumed-necessary new syntax (SU R5); (b) D2 Topic 6 classifications (D2 L122–130: no query representation exists — 6.4 Does Not Exist; no FIND/MAP/FILTER/QUERY grammar tokens — 6.5 Does Not Exist; WITH/ALL/aggregate/parallel/deterministic grammar exists — 6.3/6.6 Partially Exists); and (c) the estate scan finding that no query-expression grammar or comparison/boolean operators exist anywhere in the estate (closest: single regex-or-substring pattern in `chorais/cli/registry_loader.py` L435–445).

## 2.5 Baseline relationships §19A avoid re-founding

Observed. §19A (L568–595) records non-redefinition relationships for ADR-0095 through ADR-0100, including the ADR-0100 identity-resolution guard ("ADR‑0106 introduces no identity-resolution mechanism", L595) — the same guard ADR-0105 was required to carry, correctly inherited. The ADR-0099 relationship (L585–589: consumes vocabulary, no duplicate vocabulary) aligns with NR-6 (L215–219).

---

# 3. Estate Conflicts

No architectural conflicts. Observed alignment posture and migration pressure:

## 3.1 Query surfaces exist but are fragmented across three vocabularies (Observed)

The estate scan identified:

| Existing surface | Location | Relation to ADR-0106 |
|---|---|---|
| `registry query` CLI with trait-shaped filters (namespace/type/version/governance/provenance/regex) | `chorais/cli/main.py` L636–673, L1387–1429 | Aligns — cited by ADR-0099 §5 as Filtering evidence; ADR-0106 would own its future expression model |
| `RegistryLoader.query()` — hardcoded field matching, sorted key output | `chorais/cli/registry_loader.py` L405–465 | Aligns as existing surface; migration pressure if a formal filter expression is introduced |
| Distributed registry listing with coarse equality-only kwargs | `chorais/distributed/endpoints/registry.py` L45, L124–207 | Duplicate-mechanism risk — a second, weaker filter vocabulary |
| Identity-keyed runtime verbs (`capabilities()`, hub enumeration) | `chorais/execution/runtime_registry.py` L19; `chorais/execution/hub.py` L2406–2419 | Aligns — the trait-shaped vs identity-keyed asymmetry is already recorded in ECOS-C TR-7/TR-8 |
| Registry inspection family (incl. trust ranks, governance postures) | `chorais/cli/registry_inspector.py` L121–333 | Aligns — sibling surface; the ADR should acknowledge rather than subsume silently |
| Query-vs-mutate RBAC distinction | `chorais/distributed/endpoints/rbac.py` L112–140 | Aligns — a constraint ADR-0106 composes with, not owns |

The draft does not acknowledge any of these. This is the estate-acknowledgement gap addressed by A-1. Inferred: without A-1, ratification would repeat the gap that ADR-0103 A-13 and ADR-0105 A-1 were written to close.

## 3.2 Deterministic-output precedent exists; no AllInOrder helper (Observed)

Deterministic ordering precedent exists (`ScoredEntry` tie-break score-desc/id-asc at `chorais/memory/models.py` L231–235; sorted-key JSON output at `cli/main.py` L1416–1422; `iter_entries()` list ordering at `chorais/registry/base_registry.py` L248), but no ordered-iteration (`AllInOrder`) helper exists. Aggregation is essentially greenfield (closest: `RegistryLoader.get_summary()` count-by-namespace/category/type, `registry_loader.py` L466–478; mesh compliance score reduction at `chorais/governance/integration_bridges.py` L236). This supports the draft's deferral posture (OQ-2…OQ-5) — Recommended: cite the precedent in the A-1 estate section.

## 3.3 Grammar coupling precedent (Observed)

The only grammar machinery in the estate is the frozen Chord grammar (`docs/spec/chord/chord-ebnf-frozen.md`; `spec/chord.ebnf`; `chord/grammar/Chord.g4`), with D2 confirming the existing `WITH ALL` / `> parallel` / `> aggregate` / `> deterministic` / strategy / timeout surfaces (D2 L126, L164–172). Inferred: the draft's §3A guard and OQ-1 deferral are exactly right for this estate; any future canonical grammar must follow the frozen-contract coupling pattern.

---

# 4. Missing Decisions

## MD-1: Traversal determinism is overstated relative to the SU model (ratification-material)

Observed. NR-4 (L207–209): "Traversal semantics SHALL be deterministic." The Topic 6 SU established **two** legitimate traversal models: `All()` — unordered fan-out, ordering not guaranteed (SU §7.1, L345–373) — and `AllInOrder()` — deterministic ordering (SU §7.2). ADR-0104 §7.5 records both as anticipated (L527–541) with the ordering-source rule ("ordering shall use stable identity components consistent with ADR-0100 and ADR-0101", L541). The draft's absolute NR-4, read strictly, outlaws the unordered fan-out model the authority discussions preserved. D2 Part II (L166) classifies unordered fan-out via `WITH ALL` + `> parallel` as Class A (grammar exists; runtime backing new). Unqualified, NR-4 is in tension with the SU and with ADR-0104 §7.5. → A-2.

## MD-2: Determinism composition and replay safety are unrecorded (ratification-material)

Observed. The commission's determinism review focus requires positions on Collection Evaluation, Traversal Ordering, Aggregation Ordering, Operator Ordering, and Replay Safety. The draft addresses only operator stability (§10.2 L398–402) and traversal determinism (NR-4). Missing: the recorded-input/frozen-at-consumption posture that ADR-0105 §18B established for trust/integrity findings and ADR-0104 established for frozen selection — i.e., whether query/collection evaluation over trust findings, governance records, or resource observations consumes recorded inputs; whether aggregation ordering is deterministic; and whether query definitions are replay-relevant artefacts (the SU §5.2 explicitly lists Replay Analysis as an enabled capability of preserved query definitions, SU L261–275). → A-3.

## MD-3: Runtime-first surface evaluation posture is unrecorded (ratification-material)

Observed. SU §11.1 (L575–585) establishes the authority preference order: runtime-only → existing Chord extension → new Chord syntax. SU §13 (L693–741) requires each proposed capability to be classified A (Runtime Only) / B (Existing Chord Extension) / C (New Chord Syntax). D2 Part II performed this classification (L164–172). ADR-0106 — the ADR that owns future query surfaces — records neither the preference order nor the classification requirement. Without it, future query-surface decisions lack their governing authority posture. §3A's "no concrete grammar is ratified" is necessary but not sufficient: it bars syntax, but does not order evaluation. → A-4.

## MD-4: ADR-0099 Filtering/Discovery vocabulary relationship unreconciled (ratification-material)

Observed. ADR-0099 defines **Filtering** canonically as "narrowing a candidate set by property tests without scoring" (ADR-0099 L36) and **Discovery** as including "query surfaces" (L32). ADR-0106 P-3 (L258–264) distinguishes language-level "Filtering" from ADR-0103's Resource Filtering but never relates its language-level filtering expressions to ADR-0099's canonical Filtering term; ADDENDUM-B §3 lists "Filtering Expression" as a concern ADR-0106 determines. NR-6 (L215–219) prohibits parallel vocabulary but does not operationalise the relationship. Risk (Inferred): a reader could interpret ADR-0106's language filtering as a new, second Filtering concept. ADR-0102 L684 already anchored trait filtering to the ADR-0099 definition — ADR-0106 should do the same from the expression side. Also note (Observed): ADR-0099 binding rule 3 closes its term set as filed; Collection/Traversal/Aggregation/Operator/Grammar enter the vocabulary through ADR-0106 itself, which is consistent — but stating this prevents a future conformance dispute. → A-5.

## MD-5: Routed handoffs from ADR-0102 and ADR-0103 unrecorded (clarification)

Observed. ADR-0102 routes to ADR-0106 at three points: BC-4 (L1000–1011: query syntax, Chord grammar, query operators, collection syntax "belong exclusively to ADR-0106"), trait-filter query/operator syntax (L688), and §19 (L1035–1041). ADR-0103 routes grammar ownership (L664) and language-surface exposure (§16, L1223–1225). The draft records handoffs from ADR-0104 (§11) and ADR-0105 (§12) but not these. §16/§17 state general relationships but do not record acceptance of the routed concerns. The commission acceptance record §6 accepted handoffs "from ADR-0104" and "from ADR-0105" only, so this is completeness, not contradiction. → A-6.

## MD-6: Topic 6 SU open questions undispositioned (clarification)

Observed. SU OQ-1 (formal runtime type), OQ-2 (minimum runtime API incl. Select/All/AllInOrder/Count/Empty/Refresh), OQ-3 (persistence relationship), OQ-4 (future Chord syntax), OQ-5 (query definitions as first-class Chord entities) are not dispositioned anywhere in the draft. ADR-0105 was required (amendment A-2) to record SU OQ-3/OQ-4 explicitly rather than silently omit. ADR-0106 should record where each lands: OQ-4 maps to the draft's OQ-1; OQ-5 is a forward concern; OQ-1/OQ-2/OQ-3 are runtime-type/API/persistence concerns owned by ADR-0104's estate, not by language. → A-8.

---

# 5. Boundary Issues

No boundary violations found. All predecessor boundaries verified preserved:

| Boundary | Result | Evidence |
|---|---|---|
| ADR-0101 (Plugin/Manifest/Identity/Distribution/Registration) | Preserved (Observed) | §15 (L514–518): expression over identity only; §19A ADR-0100 line (L591–595): no identity-resolution mechanism |
| ADR-0102 (Capability/Trait/Matching/Dependencies) | Preserved (Observed) | §16 (L520–524): expression over capability/trait; NR-7 (L221–233) bars redefining Matching; no matching semantics defined |
| ADR-0103 (Resource/Observation/Filtering/Freshness/Federation) | Preserved (Observed) | P-3 (L258–264): ADR-0103 remains authoritative; §17 (L526–530); no resource semantics defined |
| ADR-0104 (Candidate/Candidate Set/Selection/Resolution/Admission/Failure/Scheduling) | Preserved (Observed) | P-1, P-2, P-4; §7.3 (L331–337): "Collections are not Candidate Sets"; §18 (L532–549); RA-1/2/3/7 |
| ADR-0105 (Provenance/Trust/Integrity/Governance Consequences) | Preserved (Observed) | §12.1–12.3: "ADR‑0105 remains owner" in each; §9.3 (L387–391): Aggregation ≠ Governance; §19 (L551–566); RA-6/RA-8 |
| ADR-0096 (Deterministic Selection/Identity Freeze) | Preserved with a gap (see MD-2) | §19A L573–575 one-line composition statement; no frozen-selection/replay composition clause — addressed by A-3 |
| ADR-0099 (Vocabulary) | Preserved with a gap (see MD-4) | NR-6 + §14.3 + §19A; Filtering/Discovery reconciliation missing — addressed by A-5 |
| ADR-0100 A5 (no identity resolution) | Preserved (Observed) | §19A L595 |
| ADR-0006 (Compatibility) | Preserved by omission (Observed) | No compatibility claims anywhere in the draft; no §18D-style relationship exists — covered by A-1's estate-section requirement |

Boundary observation (Inferred): the draft's ownership language ("ADR‑0106 owns query surfaces", §6.1) is architectural ownership of the *surface*, not of the surfaced concepts — RA-8 explicitly rejects the conflation. Consistent throughout.

---

# 6. Addenda Assessment

All three addenda are assessed as **Necessary, Consistent, and correctly placed as informational appendices** — with harmonisation clarifications (A-7).

## ADDENDUM-A — Language Ownership & Boundary Register

Assessment: Useful and near-necessary. Observed: it consolidates the ownership envelope (§2, L781–801), non-granted list (§3, L805–847), allowed-behaviour rule with examples (§4, L851–876), and an ownership matrix (§5, L880–936). It is substantially **redundant with the body** (§4, §6, NR-1, §15–19) — redundancy here is protective rather than harmful, since the register's stated purpose is to prevent re-litigation. Recommended placement: **Appendix to the ADR body** (current placement, post-§23, is correct); do NOT split into a separate artefact, which would decouple the register from the ADR it protects. Inconsistency (Observed): ADDENDUM-A §2's granted-ownership list (eight items incl. "Language-Level Expressions", "Language-Level Collection Behaviour") is wider than the body §4 ownership list (five items) — harmonise or mark the addendum list as inclusive-of-expressions (A-7).

## ADDENDUM-B — Collection Semantics Intake Register

Assessment: Necessary as an intake record. Observed: it correctly records ADR-0104's routed deferrals (§2, L971–1003), the Meaning/Expression ownership split for candidate sets (§4, L1029–1041: ADR-0104 owns Candidate Set Meaning; ADR-0106 owns Candidate Set Expression), and the eight collection sources with ownership unchanged (§5, L1045–1067). Tension (Observed): §3 (L1007–1025) says ADR-0106 "is expected to determine" traversal/aggregation/mapping/filtering/composition/projection behaviour, and §6 (L1071–1085) says these are "expected to be resolved by ADR-0106" — while the body defers the same concerns via OQ-2/OQ-3/OQ-4/OQ-5. Recommended: reframe §6 resolution timing as "resolved through the ADR's Open Questions (OQ-1…OQ-7) or successor authority decisions", removing the implication of in-ADR resolution (A-7). Coherence check: the ADR remains coherent with the addendum treated as a normative appendix — indeed nothing in ADDENDUM-B is normative (Status: Informational; §1: "No collection semantics are ratified within this addendum").

## ADDENDUM-C — Successor Handoff Register

Assessment: Necessary as a completeness ledger; low risk. Observed: §2/§3 record the ADR-0104/0105 handoffs with Accepted status, matching body §11/§12. §4 "Programme-Derived Handoffs" (L1161–1181: Query Language, Expression Model, Grammar, Operator Model, Collection Behaviour) is vague in sourcing (Inferred: these derive from the commission and programme record rather than a specific predecessor section) — acceptable for a register, worth a sourcing note under A-7. §5 explicit non-handoffs (L1185–1207) and §7 programme-completion stack (L1247–1272) are correct and match the commission acceptance record §5/§9.

Placement conclusion (Recommended): retain all three addenda inside the ADR file as informational appendices; add a body pointer (one sentence in §4 or a new short §24/Appendix note) so the body cross-references them and their informational status; do not promote them into the normative body; do not extract them to separate artefacts.

---

# 7. Recommended Amendments

No architectural redesign. No scope expansion. The following amendments use the intent described above and remain within ADR-0106 scope.

## Ratification-Material

### A-1 — Estate and earlier-baseline relationship section + consumption-inventory guardrail

Add a dedicated section (pattern: ADR-0103 A-1, ADR-0104 A-1, ADR-0105 A-1) recording:

- Relationship statements for the earlier estate ADRs relevant to query/expression surfaces (at minimum ADR-0005, ADR-0006, ADR-0007, ADR-0010–0013, ADR-0018–0022, ADR-0048, ADR-0054 — each Consumed/Clarified/Extends/Supersedes designation), per §18C precedent.
- Acknowledgement of existing query surfaces (Observed estate): `registry query` CLI trait-shaped filters (`cli/main.py` L636–673, L1387–1429; `cli/registry_loader.py` L405–465), distributed registry listing (`distributed/endpoints/registry.py` L124–207), registry inspection family (`cli/registry_inspector.py` L121–333), identity-keyed runtime verbs (`execution/runtime_registry.py` L19; `execution/hub.py` L2406–2419), and the query/mutate RBAC distinction (`distributed/endpoints/rbac.py` L112–140) — consumed, not redefined; no runtime modification authorised by ADR-0106.
- Acknowledgement of deterministic-output precedent (`memory/models.py` ScoredEntry L231–235; sorted-key output `cli/main.py` L1416–1422) and of the absence of any existing query-expression grammar or comparison/boolean operators.
- A consumption-inventory guardrail: existing surfaces are acknowledged as estate facts; ADR-0106 owns their future language model, not their current implementation; the trait-shaped vs identity-keyed asymmetry (ECOS-C TR-7/TR-8) is acknowledged as migration pressure, not resolved here.

### A-2 — Traversal determinism qualification + All()/AllInOrder() disposition

- Qualify NR-4: deterministic ordering SHALL be available and SHALL be used where ordering matters; explicitly record unordered fan-out (`All()`) as a legitimate, distinct traversal model per Topic 6 SU §7.1 and ADR-0104 §7.5 — traversal determinism is a property of the ordered model, not a prohibition on the unordered model.
- Record the deterministic-ordering-source rule: ordering shall use stable identity components consistent with ADR-0100 and ADR-0101 (ADR-0104 §7.5 L541).
- Record both anticipated traversal models as accepted inputs (anticipated-not-ratified posture inherited from ADR-0104 §7.5; no API surface mandated).

### A-3 — Determinism composition and replay-safety clause

Add a determinism composition section (pattern: ADR-0105 §18B):

- Query, traversal, aggregation and operator evaluation consume recorded inputs; inputs are frozen at point of consumption (composition with ADR-0105 §18B recorded-input freezing and ADR-0104 frozen-selection ownership).
- Aggregation ordering: aggregation over collections SHALL be order-stable where order-sensitive (deterministic aggregation posture), or explicitly declare aggregation order-insensitivity per operator; no operator may derive nondeterministic meaning from unordered traversal.
- Replay safety: query definitions are replay-relevant artefacts (SU §5.2); ADR-0096 replay identity and ADR-0104 replay ownership are preserved; ADR-0106 introduces no alternate replay logic; replay of query evaluation is new evaluation under current state, consistent with ADR-0105 §6A.3 replay-is-new-execution.

### A-4 — Runtime-first surface evaluation posture

Record as normative drafting input from the Topic 6 SU:

- The authority preference order for future query-surface capability: runtime-only → existing Chord extension → new Chord syntax (SU §11.1).
- The classification requirement: each proposed capability classified A (Runtime Only) / B (Existing Chord Extension) / C (New Chord Syntax) before implementation (SU §13).
- Explicit statement: ADR-0106 ratifies no Chord syntax (extending §3A); new-syntax adoption requires future authority disposition.

### A-5 — ADR-0099 vocabulary reconciliation

- Record that ADR-0106's language-level filtering expressions express ADR-0099's canonical Filtering (narrowing by property tests without scoring) and ADR-0103's Resource Filtering — they do not create a second Filtering concept (NR-6 operationalised).
- Record the Discovery relationship: ADR-0099's Discovery definition includes query surfaces; ADR-0106 owns the language model of those surfaces, not the discovery mechanisms (composed with ADR-0098 participation).
- Record that Collection, Traversal, Aggregation, Operator, Grammar, Query Surface enter the resolution vocabulary through ADR-0106 per ADR-0099 binding rule 3 (term set closed as filed; new terms enter via their own ADR).

## Clarifications

### A-6 — Handoff completeness (ADR-0102 / ADR-0103)

Record accepted handoffs from ADR-0102 (BC-4 L1000–1011: query syntax/grammar/operators/collection syntax exclusively ADR-0106; L688 trait-filter query/operator syntax; §19) and ADR-0103 (L664 grammar ownership; §16 language-surface exposure) alongside §11/§12, in the same accepted-handoff form.

### A-7 — Addenda harmonisation

- Add a body pointer marking ADDENDUM-A/B/C as informational appendices to this ADR.
- Harmonise ADDENDUM-A §2 granted-ownership list with body §4 (or mark the addendum list as inclusive of derived expression concerns).
- Reframe ADDENDUM-B §3/§6 "expected to be resolved by ADR-0106" as resolution-through-OQ posture (OQ-1…OQ-7 / successor authority decisions).
- Add a sourcing note to ADDENDUM-C §4 programme-derived handoffs (commission + programme record).

### A-8 — Topic 6 SU open-question disposition

Record the disposition of SU OQ-1…OQ-5: OQ-4 (future Chord syntax) → tracked by ADR-0106 OQ-1; OQ-5 (query definitions as first-class Chord entities) → forward concern, recorded-not-adopted; OQ-1/OQ-2/OQ-3 (runtime type, minimum API, persistence) → ADR-0104-owned runtime concerns, outside ADR-0106 language scope; explicit acknowledgment rather than silent omission (ADR-0105 A-2 precedent).

### A-9 — Collection view guard

Strengthen §13.2: query and collection evaluation create no new architectural objects; collections are expressive views over concepts owned by their governing ADRs; membership semantics govern expression, not existence (consistent with §13.3 and RA-8).

### A-10 — Header Blocks clarification

The header `Blocks:` field (L8) references the Plugin Architecture Open Questions Review — a programme artefact, not a successor ADR. Add a one-line note (or record in §1/§23) that this is intentional: ADR-0106 is the final planned ADR and its blocks-relationship is to the programme-level review, per commission §11 and the ADR-0105 commission §11 precedent.

---

# 8. Programme Completion Assessment

Observed. With ADR-0106 ratified, the programme's planned ownership set completes:

| Dimension | Owner | Expression |
|---|---|---|
| Identity | ADR-0101 (+ ADR-0100) | ADR-0106 §15 |
| Capability/Trait | ADR-0102 | ADR-0106 §16 |
| Resource | ADR-0103 | ADR-0106 §17 |
| Candidate/Selection/Resolution/Admission | ADR-0104 | ADR-0106 §18 |
| Provenance/Trust/Integrity/Governance | ADR-0105 | ADR-0106 §19, §12 |
| Language | ADR-0106 | — |

Inferred: the six-ADR baseline is coherent — each dimension has an owner; ADR-0106 adds the expression layer without re-founding any prior dimension. Remaining gaps are all **deliberate deferrals**, not omissions: canonical grammar (OQ-1), canonical operator set (OQ-2), evaluation model (OQ-6), optimisation (OQ-7), plus SU OQ-5 (forward concern). The programme-level Plugin Architecture Open Questions Review (scheduled after ADR-0106 ratification per ADR-0105 commission §11 and this ADR's header Blocks field) is the designated destination for these. Recommended: no successor ADR is required to complete the planned programme; the Open Questions Review should inventory the ADR-0106 OQ-1…OQ-7, the SU OQ disposition (A-8), and predecessor OQs routed forward by ADR-0103/0104/0105.

---

# 9. Ratification Readiness Assessment

## Verdict

```text
PASS WITH AMENDMENTS
```

## Reasoning

Observed: ADR-0106 faithfully captures the Topic 6 Shared Understanding where it speaks: Candidate Set ≠ Query ≠ Selection, rehydration/query-preservation concepts are correctly left to ADR-0104 (§7.3, §18), no syntax is adopted (§3A), and the language concerns deferred by ADR-0104 §7.5/§20 and ADR-0105 are accepted with correct ownership retained by predecessors. The central Meaning ≠ Expression boundary is established more thoroughly than any boundary in the preceding five ADRs, and no boundary violation was found against any of the nine checked baselines.

Ratification-material gaps remain (A-1…A-5): the missing estate/earlier-baseline section is a departure from the established ratification precedent (every ADR from 0103 onward required it); NR-4 as written conflicts with the SU's unordered-fan-out traversal model; the determinism-composition/replay posture is below the ratified baseline pattern; the runtime-first posture is an authority determination that must live in the language-owning ADR; and the ADR-0099 Filtering relationship must be reconciled to prevent a second-Filtering reading. Each is amendable without redesign; none undermines the core architecture.

With A-1…A-10 applied and verified, ADR-0106 is expected to be ratification-ready and to complete the planned Plugin Architecture Programme baseline.

## Amendment Summary

| # | Type | Subject |
|---|---|---|
| A-1 | Ratification-material | Estate + earlier-baseline relationships; consumption-inventory guardrail |
| A-2 | Ratification-material | NR-4 traversal-determinism qualification; All()/AllInOrder() disposition; ordering-source rule |
| A-3 | Ratification-material | Determinism composition clause; aggregation ordering; replay safety |
| A-4 | Ratification-material | Runtime-first surface evaluation posture; A/B/C classification requirement |
| A-5 | Ratification-material | ADR-0099 Filtering/Discovery vocabulary reconciliation; vocabulary-entry rule |
| A-6 | Clarification | Handoff completeness from ADR-0102 (BC-4, §19, L688) and ADR-0103 (§16, L664) |
| A-7 | Clarification | Addenda harmonisation: body pointer, list alignment, ADDENDUM-B resolution timing, sourcing note |
| A-8 | Clarification | Topic 6 SU OQ-1…OQ-5 explicit disposition |
| A-9 | Clarification | Collection view guard (no new architectural objects) |
| A-10 | Clarification | Header Blocks-field clarification (programme review artefact) |

---

*Review artefact for the ADR-0106 lifecycle. No ADR text was rewritten; no ratification performed. Findings labelled Observed / Inferred / Recommended per the ADR-0101–ADR-0105 review precedent.*