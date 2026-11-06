# CORE-D2 — ADR-0106 Chord Query Surfaces & Collection Semantics: Implementation Record

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:5:chord-query-surfaces` (Stratum 5)
Authority basis: Stratum 5 commission (Class A Runtime Only; §6A — no Chord syntax adopted; query-expression vs query-execution separation; explicit collection semantics; Empty Set Rule; DT-0106-01…04 mandatory); ADR-0106 ratified (digest L508–605); CORE-D1 implementation digest + CORE-R3/CORE-R5 discipline
Date: 2026-11-04

## 1. Execution order (per authority)

1. **§19C Surface Disposition Record** — `CORE-D2-ADR-0106-SURFACE-DISPOSITIONS.md`: 7 CONSUME (live surfaces), 2 CONSUME (verified absence facts), 0 SUPERSEDE, 0 modifications. Recorded **before** implementation. Includes grep-verified absence of any canonical grammar and any canonical operator model.
2. **Acceptance Criteria (CORE-R5)** — `CORE-D2-ADR-0106-ACCEPTANCE-CRITERIA.md`: 17 criteria + validation-matrix row, authored **before** implementation. Status at authoring: IMPLEMENTING.
3. **Implementation** — two net-new modules (below).
4. **Validation** — unit + dark suites including DT-0106-01…04 (below).
5. **Compliance Register update** — ADR-0106 → **IMPLEMENTED** (CORE-ADR-COMPLIANCE-REGISTER.md).

## 2. Implementation surfaces

### `chorais/execution/query_surface_contract.py` (net-new)

| Surface | ADR basis | Behaviour |
|---|---|---|
| `QUERY_SURFACE_CONCEPT_FAMILIES` + `CONCEPT_FAMILY_OWNERS` | §6.2, §6.3, NR-1, ADDENDUM-A | The eight expressible families (Identity…Governance) with their governing ADRs recorded beside every exposure — expressible ≠ owned. `QuerySurface.exposes` refuses any owner other than the concept's governing ADR (`QuerySurfaceOwnershipError`). |
| `QuerySurface` + `describe()` | §6.1 | The query-surface entry point: expression-only by construction; no mutation verb exists on the type. `assert_query_surface_is_expression_only` refuses mutation purposes loudly (§13.2; backs the §19C query-vs-mutate RBAC consumption — expression creates no new authorisation path because it performs no mutation at all). |
| `classify_language_capability` + `assert_no_chord_syntax_adopted` + `QUERY_SYNTAX_ADOPTED = False` | §6A | Runtime-first classification gate: A/B/C classes with the ratified evaluation order; C (New Chord Syntax) adoption refused loudly (separate authority disposition required); unratified evaluation orders refused. **No parser, no grammar, no syntax tokens anywhere.** |
| `QueryOperator` + `interpret_operator` + `operator_interpretation_stable` | §10, NR-5, §10.3, NR-7 | Stable operator meanings: deterministic interpretation over equivalent inputs (`OperatorSemanticsError` on divergence); operators duplicating protected concept terms (Filtering, Selection, Resolution, Matching, …) refused at construction and registration. |
| `ADR_0106_VOCABULARY_ENTRIES` + `vocabulary_term_owner` + `assert_no_parallel_vocabulary` | §14.3, §14.4, NR-6 | Vocabulary entry of Collection/Traversal/Aggregation/Operator/Grammar/Query Surface through ADR-0106 per ADR-0099 binding rule 3; protected ADR-0099/estate terms keep their governing ADRs (Filtering → ADR-0103; expression ownership remains ADR-0106); unknown terms raise loudly; re-declaration under a new owner refused. |

### `chorais/execution/collection_semantics.py` (net-new)

| Surface | ADR basis | Behaviour |
|---|---|---|
| `MemberView` + `Collection` + `empty_collection` | NR-2, NR-3, §7.1, §13.2 | Collections as first-class expressive views over existing objects; membership governs expression, not existence — a view cannot be fabricated from a reference alone (`member is None` refused loudly); mutation-verb purposes refused. |
| `collection_over_candidate_set` / `collection_containing_candidate_set` | §7.3, §11 handoff, P-1, P-2 | Collections may contain Candidate Sets without being one (type-confusion guard `assert_collection_is_not_candidate_set`); UNREALISED candidate sets refused loudly (expression cannot realise — realisation remains ADR-0104); REALISED_EMPTY wraps as a representable empty-candidate-set member. |
| `collection_over_findings` | §12, P-4, NR-7 | Read-through over ADR-0105 findings/records by reference; consumed objects are never created, evaluated or altered. |
| `collection_result_semantics` + `classify_resolution_outcome` | authority directives | Explicit SINGLE_RESULT / CANDIDATE_SET / COLLECTION_RESULT / EMPTY_RESULT semantics and Successful / Partial / No resolution postures — all first-class, none an error. |
| `traverse_unordered` / `traverse_ordered` + `TraversalResult` | NR-4, §8.4 | Two legitimate, distinct models: All()-class visits all with no ordering guarantee; AllInOrder()-class deterministically orders by stable identity components (runtime policy = member reference; **never `hash()`**), with an explicit-policy override slot. Model/promise mismatches refused. `ORDERED_TRAVERSAL_NOT_FROZEN_NOTE` carried on every ordered result. |
| Live-source traversal | §8.4 not-frozen property | `traverse_ordered` accepts a live collection-source callable; each traversal re-reads underlying members, so post-traversal changes are reflected — ordered traversal is not frozen results, not replay, not historical reconstruction. |
| `aggregate` + `AggregationResult` | NR-8, §9, §7.4 | Aggregation consumes collections and derives information (illustrative count/describe/group — no syntax ratified); the result carries no membership, so aggregation cannot alter membership; `membership_signature` (SHA-256 over canonical member refs) enables bit-identity verification. |
| `project` | §13.3 | Projection exposes existing information only; unexposed attributes refused loudly; empty collection projects to an empty tuple. |
| `single_member` + `assert_no_fabrication_from_empty` + `EMPTY_SET_RULE_NOTE` | Empty Set Rule (authority) | Emptiness is first-class; every derivation path over an empty collection refuses to synthesise a member or fabricate a candidate. |
| `record_query_evaluation` + `replay_query_evaluation` + `QueryEvaluationRecord` | §19D | Query evaluation consumes recorded inputs frozen at consumption (composing ADR-0105 `freeze_evaluation_inputs`; empty collections record no frozen input); deterministic SHA-256 evaluation digest; replay is a **new evaluation** (verify-not-recompute via `verify_frozen_input_equality`), never result reconstruction. |

Consumed by reference (no modification): ADR-0104 `CandidateSet`/`Candidate`/`realise_candidate_set`/`CandidateSetLifecycle`; ADR-0105 `FrozenEvaluationInput`/`freeze_evaluation_inputs`/`verify_frozen_input_equality`; ADR-0106-owned `QUERY_SURFACE_CONCEPT_FAMILIES`.

## 3. Acceptance criteria results

| Criterion | Result | Evidence |
|---|---|---|
| AC-0106-1 Collections over every expressible family without ownership change | **MET** | Unit: `test_collections_form_over_every_expressible_family`; ownership guard `test_query_surface_refuses_unknown_family_and_wrong_owner`; structural: no module claims concept ownership |
| AC-0106-2 Evaluation never creates/destroys/mutates objects | **MET** | Dark: `test_dt_0106_02_*`, `test_expression_never_creates_destroy_or_mutate_objects`; unit `test_member_view_refuses_fabrication_from_reference_alone`; structural: no object-construction path (views require existing members) |
| AC-0106-3 Unordered traversal visits all, no ordering guarantee | **MET** | Unit `test_unordered_traversal_visits_all_without_ordering_guarantee`; dark `test_dt_0106_01_unordered_model_makes_no_ordering_promise` |
| AC-0106-4 Ordered traversal identical across runs via stable identity | **MET** | Dark DT-0106-01 `test_dt_0106_01_ordered_traversal_is_deterministic_across_runs` |
| AC-0106-5 Explicit policy overrides runtime policy; no policy ratified | **MET** | Unit `test_explicit_ordering_policy_overrides_runtime_policy`, `test_ordering_policy_must_produce_string_keys`; structural: policy is a consumed slot (no mechanism ratified) |
| AC-0106-6 Ordered traversal not frozen; not replay; not reconstruction | **MET** | Dark DT-0106-01 `test_dt_0106_01_ordered_traversal_is_not_frozen_results` (live-source post-traversal leg) |
| AC-0106-7 Aggregation membership bit-identical | **MET** | Unit `test_aggregation_leaves_membership_bit_identical` (SHA-256 membership signature before/after all operations, incl. candidate-set-containing collections) |
| AC-0106-8 Operator stability; no concept redefinition | **MET** | Dark DT-0106-04 `test_dt_0106_04_operator_meanings_stable_over_equivalent_inputs`, `test_dt_0106_04_divergent_operator_meanings_are_refused`; unit `test_operators_may_not_redefine_protected_concepts` |
| AC-0106-9 NR-7 composition (P-1…P-4) | **MET** | Unit `test_collections_form_over_every_expressible_family` + candidate-set/finding consumption tests; structural: no selection/resolution/admission/trust-evaluation code in Stratum 5 modules |
| AC-0106-10 §12 read-through to ADR-0105 data | **MET** | Unit `test_collections_read_through_adr_0105_findings_without_altering_them` (by-reference carriage; finding tuple unchanged) |
| AC-0106-11 §19D recorded-input determinism; replay = new evaluation | **MET** | Dark DT-0106-02 `test_dt_0106_02_recorded_input_determinism_and_frozen_inputs` |
| AC-0106-12 Empty-set rule; no synthetic result / fabricated candidate | **MET** | Dark DT-0106-02 `test_dt_0106_02_empty_collection_is_preserved_never_fabricated`; unit `test_empty_collection_is_first_class_and_never_fabricates` |
| AC-0106-13 Explicit result semantics; Successful/Partial/No resolution | **MET** | Dark DT-0106-03 `test_dt_0106_03_incompatible_constraints_fail_deterministically`, `test_dt_0106_03_result_semantics_classes_are_distinguishable` |
| AC-0106-14 Equivalent expressions → equivalent semantics + identity | **MET** | Dark DT-0106-04 `test_dt_0106_04_equivalent_expressions_yield_equivalent_semantics_and_identity` |
| AC-0106-15 Vocabulary entry per binding rule 3; no parallel vocabulary | **MET** | Unit `test_vocabulary_entries_record_ownership`, `test_protected_concept_terms_remain_with_their_governing_adrs`, `test_parallel_vocabulary_is_refused` |
| AC-0106-16 §6A gate; no syntax adopted | **MET** | Unit `test_language_capability_classification_gate`, `test_no_chord_syntax_is_adopted`; dark `test_section_6a_gate_refuses_new_chord_syntax` |
| AC-0106-17 §19C estate preservation | **MET** | Dispositions record completed before implementation; git status confirms Stratum 5 touched only net-new files (`query_surface_contract.py`, `collection_semantics.py`, two test files, records). Pre-existing `hub.py` modification (Stratum 3 FB-3 removal) predates Stratum 5 and is outside this stratum's changeset. Trait-shaped vs identity-keyed asymmetry remains recorded migration pressure. |

**17/17 criteria MET.**

## 4. Validation evidence

| Suite | Result |
|---|---|
| Stratum 5 unit (`tests/unit/test_ecoscore_query_collection.py`) | **43 passed** |
| Stratum 5 dark (`tests/dark/test_ecoscore_query_collection_dark.py`) — DT-0106-01, DT-0106-02, DT-0106-03, DT-0106-04 + boundary darks | **15 passed** |
| Full unit suite (`uv run pytest tests/unit -q`) | **9831 passed, 1 skipped** (baseline 9788 + 43) |
| Full dark suite (`PYTHONPATH=. uv run pytest tests/dark -q`) | **324 passed** (baseline 309 + 15) |
| Diagnostics | Both modules clean (0 errors/warnings) |
| Ruff | Only tolerated findings (RUF022/UP035/UP037 — consistent with all prior strata modules); test files clean after `--fix` + one manual set-comprehension rewrite |

Invocation note (pre-existing, unchanged from baseline): `tests/dark/` carries no `__init__.py`, and `test_ecoscore_resolution_pipeline_dark.py` imports from `tests.unit`; the dark suite therefore runs with `PYTHONPATH=.`. This quirk predates Stratum 5 and is not modified by it.

## 5. Boundary compliance

- **Class A Runtime Only:** no parser, no grammar, no syntax tokens; `QUERY_SYNTAX_ADOPTED = False` enforced by `assert_no_chord_syntax_adopted`; §6A C-classification refused loudly. Grammar ownership is a boundary placeholder + §14.4 vocabulary-entry constants, not an artefact.
- **Query-expression vs query-execution separation:** no module selects, resolves, admits, evaluates trust/integrity/governance or executes; collections are views; ADR-0104 owns realisation/selection/resolution (UNREALISED candidate sets refused); ADR-0105 owns trust/integrity/provenance evaluation (read-through only, by reference); ADR-0103 filtering is consumed, never redefined (no filter operator exists in Stratum 5).
- **Empty Set Rule:** `EmptyCollectionFabricationError` guards every derivation path; empty/EMPTY_RESULT/NO_RESOLUTION are first-class everywhere (traversal, projection, aggregation, evaluation records).
- **§19C estate:** seven code surfaces untouched; two absence facts verified by grep; zero modifications.
- **RBAC:** expression surfaces are read-only by construction; no new authorisation path created (viewer/operator distinction consumed, §19C surface 6).

## 6. Programme position after Stratum 5

All six implementation strata are complete:

| ADR | Status |
|---|---|
| ADR-0101 | IMPLEMENTED |
| ADR-0102 | IMPLEMENTED |
| ADR-0103 | IMPLEMENTED |
| ADR-0104 | IMPLEMENTED |
| ADR-0105 | IMPLEMENTED |
| ADR-0106 | **IMPLEMENTED** |

ECOS-CORE transitions from **Foundation Construction** to **Cross-ADR Integration / Golden Validation / Operational Validation / Acceptance Assessment** (CORE-D6/CORE-D7; CORE-R3 integration + golden pass across Strata 1–5; ADR Compliance Register progression to VALIDATED per Addendum A/B evidence gates). IMPLEMENTED ≠ VALIDATED — integration, golden-path and programme-level validation remain outstanding.

## 7. Record status

STRATUM 5 IMPLEMENTATION COMPLETE. ADR-0106 → IMPLEMENTED (evidence-gated; VALIDATED not claimable at this stratum). No AS-T1/architecture questions reopened; no §19C surface modified; no Chord syntax adopted.