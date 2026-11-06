"""ECOS-CORE Stratum 5 — ADR-0106 unit tests.

Behavioural coverage for the query-surface, collection-semantics, traversal,
aggregation, projection and query-evaluation-record contracts (AC-0106-1, 3,
5, 7, 8 unit sides, 9, 10, 13, 15, 16 plus §6A gate, §12 read-through and
§19D record construction).
"""

from __future__ import annotations

import pytest
from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateSet,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.collection_semantics import (
    AGGREGATION_OPERATIONS,
    COLLECTION_IS_NOT_CANDIDATE_SET_NOTE,
    EMPTY_SET_RULE_NOTE,
    ORDERED_TRAVERSAL_NOT_FROZEN_NOTE,
    PROJECTION_EXPOSURE_NOTE,
    RUNTIME_ORDERING_POLICY_NAME,
    AggregationContractError,
    AggregationResult,
    Collection,
    CollectionContractError,
    CollectionMembershipError,
    CollectionMutationError,
    CollectionResultSemantics,
    EmptyCollectionFabricationError,
    ProjectionContractError,
    QueryEvaluationRecord,
    ResolutionOutcome,
    TraversalContractError,
    TraversalModel,
    TraversalResult,
    aggregate,
    assert_collection_is_not_candidate_set,
    assert_no_fabrication_from_empty,
    classify_resolution_outcome,
    collection_containing_candidate_set,
    collection_over_candidate_set,
    collection_over_findings,
    collection_result_semantics,
    empty_collection,
    explicit_ordering_key,
    member_from_reference,
    membership_signature,
    project,
    record_query_evaluation,
    replay_query_evaluation,
    single_member,
    traverse_ordered,
    traverse_unordered,
)
from chorais.execution.query_surface_contract import (
    ADR_0099_PROTECTED_CONCEPT_TERMS,
    ADR_0106_VOCABULARY_ENTRIES,
    LANGUAGE_CAPABILITY_CLASSES,
    LANGUAGE_CAPABILITY_EVALUATION_ORDER,
    NO_SYNTAX_ADOPTED_NOTE,
    QUERY_SYNTAX_ADOPTED,
    LanguageClassificationError,
    OperatorSemanticsError,
    QueryOperator,
    QuerySurface,
    QuerySurfaceContractError,
    QuerySurfaceMutationError,
    QuerySurfaceOwnershipError,
    VocabularyReconciliationError,
    assert_no_chord_syntax_adopted,
    assert_no_parallel_vocabulary,
    assert_query_surface_is_expression_only,
    classify_language_capability,
    interpret_operator,
    operator_interpretation_stable,
    register_query_operator,
    vocabulary_term_owner,
)
from chorais.execution.trust_evaluation import TrustFinding


def _candidate_set() -> CandidateSet:
    return realise_candidate_set(
        [
            Candidate(reference="plugin-a@1.0.0", basis="matching basis"),
            Candidate(reference="plugin-b@2.0.0", basis="filtering basis"),
            Candidate(reference="plugin-c@1.5.0", basis="selection basis"),
        ],
        producer_evidence=("unit-test-producer",),
    )


def _trust_findings() -> tuple[TrustFinding, ...]:
    return (
        TrustFinding(subject="plugin-a@1.0.0", stance="POSITIVE", basis=("e1",)),
        TrustFinding(subject="plugin-b@2.0.0", stance="NO_FINDING", basis=("e2",)),
    )


# --- AC-0106-1: collections over expressible concept families -------------


def test_query_surface_records_owner_by_reference():
    surface = QuerySurface(
        surface_id="candidate-query",
        concept_family="CANDIDATE",
        purpose="express and traverse candidate concepts",
    )
    assert surface.exposes == (("CANDIDATE", "ADR-0104"),)
    description = surface.describe()
    assert description["exposes"] == "CANDIDATE:ADR-0104"
    assert "ownership remains unchanged" in description["ownership_note"]


def test_query_surface_refuses_unknown_family_and_wrong_owner():
    with pytest.raises(QuerySurfaceContractError):
        QuerySurface(
            surface_id="bad",
            concept_family="PLUGIN",
            purpose="express",
        )
    with pytest.raises(QuerySurfaceOwnershipError):
        QuerySurface(
            surface_id="grabby",
            concept_family="TRUST",
            purpose="express trust",
            exposes=(("TRUST", "ADR-0106"),),
        )


def test_collections_form_over_every_expressible_family():
    candidate_view = collection_over_candidate_set(_candidate_set())
    assert all(view.family == "CANDIDATE" for view in candidate_view.members)

    trust_view = collection_over_findings("TRUST", _trust_findings())
    assert {view.family for view in trust_view.members} == {"TRUST"}

    # A collection may contain a Candidate Set without being one (§7.3).
    wrapped = collection_containing_candidate_set(_candidate_set())
    assert isinstance(wrapped.members[0].member, CandidateSet)
    assert not isinstance(wrapped, CandidateSet)


def test_member_view_refuses_fabrication_from_reference_alone():
    with pytest.raises(CollectionMembershipError):
        member_from_reference("plugin-ghost@9.9.9", "CANDIDATE", None)
    with pytest.raises(CollectionMembershipError):
        member_from_reference("", "CANDIDATE", object())
    with pytest.raises(CollectionMembershipError):
        member_from_reference("plugin-a@1.0.0", "SCHEDULING", object())


def test_collection_purpose_refuses_mutation_verbs():
    with pytest.raises(CollectionMutationError):
        Collection(members=(), purpose="register new plugins")


# --- AC-0106-13: explicit result semantics --------------------------------


def test_result_semantics_are_explicit_and_distinguishable():
    assert collection_result_semantics(empty_collection()) is CollectionResultSemantics.EMPTY_RESULT
    single = Collection(
        members=(member_from_reference("plugin-a@1.0.0", "CANDIDATE", "obj"),)
    )
    assert collection_result_semantics(single) is CollectionResultSemantics.SINGLE_RESULT
    wrapped = collection_containing_candidate_set(_candidate_set())
    assert collection_result_semantics(wrapped) is CollectionResultSemantics.CANDIDATE_SET
    expanded = collection_over_candidate_set(_candidate_set())
    assert collection_result_semantics(expanded) is CollectionResultSemantics.COLLECTION_RESULT


def test_resolution_outcome_classification():
    assert classify_resolution_outcome(0) is ResolutionOutcome.NO_RESOLUTION
    assert classify_resolution_outcome(2, expected=5) is ResolutionOutcome.PARTIAL_RESOLUTION
    assert classify_resolution_outcome(5, expected=5) is ResolutionOutcome.SUCCESSFUL_RESOLUTION
    assert classify_resolution_outcome(3) is ResolutionOutcome.SUCCESSFUL_RESOLUTION


# --- AC-0106-3 / AC-0106-5: traversal models and ordering-policy slot ------


def test_unordered_traversal_visits_all_without_ordering_guarantee():
    result = traverse_unordered(collection_over_candidate_set(_candidate_set()))
    assert result.model is TraversalModel.UNORDERED
    assert result.ordering_guaranteed is False
    assert len(result.visit_order) == 3
    assert set(result.visit_order) == {
        "plugin-a@1.0.0",
        "plugin-b@2.0.0",
        "plugin-c@1.5.0",
    }


def test_traversal_results_validate_their_model():
    with pytest.raises(TraversalContractError):
        TraversalResult(
            model=TraversalModel.ORDERED,
            ordering_guaranteed=False,
            visit_order=("a",),
        )
    with pytest.raises(TraversalContractError):
        TraversalResult(
            model=TraversalModel.UNORDERED,
            ordering_guaranteed=True,
            visit_order=("a",),
        )


def test_ordered_traversal_is_deterministic_over_stable_identity():
    first = traverse_ordered(collection_over_candidate_set(_candidate_set()))
    second = traverse_ordered(collection_over_candidate_set(_candidate_set()))
    assert first.ordering_guaranteed is True
    assert first.visit_order == second.visit_order
    assert first.visit_order == (
        "plugin-a@1.0.0",
        "plugin-b@2.0.0",
        "plugin-c@1.5.0",
    )


def test_explicit_ordering_policy_overrides_runtime_policy():
    collection = collection_over_candidate_set(_candidate_set())

    runtime = traverse_ordered(collection)
    assert runtime.visit_order == ("plugin-a@1.0.0", "plugin-b@2.0.0", "plugin-c@1.5.0")

    version_policy = explicit_ordering_key(lambda view: view.member_ref.split("@")[1])
    overridden = traverse_ordered(collection, policy=version_policy)
    assert overridden.visit_order != runtime.visit_order
    assert overridden.visit_order == (
        "plugin-a@1.0.0",
        "plugin-c@1.5.0",
        "plugin-b@2.0.0",
    )


def test_ordering_policy_must_produce_string_keys():
    collection = collection_over_candidate_set(_candidate_set())
    bad_policy = explicit_ordering_key(lambda view: 42)  # type: ignore[arg-type,return-value]
    with pytest.raises(TraversalContractError):
        traverse_ordered(collection, policy=bad_policy)


def test_ordered_traversal_note_records_not_frozen_posture():
    result = traverse_ordered(collection_over_candidate_set(_candidate_set()))
    assert "not frozen results" in result.note
    assert ORDERED_TRAVERSAL_NOT_FROZEN_NOTE in result.note


# --- AC-0106-7: aggregation never alters membership ------------------------


def test_aggregation_operations_derive_information():
    collection = collection_over_candidate_set(_candidate_set())
    count = aggregate(collection, "count")
    assert count.derived["count"] == 3
    describe = aggregate(collection, "describe")
    assert describe.derived["families"] == ["CANDIDATE"]
    assert len(describe.derived["members"]) == 3
    grouped = aggregate(collection, "group", key=lambda view: view.member_ref.split("@")[0])
    assert grouped.derived["plugin-a"] == ("plugin-a@1.0.0",)


def test_aggregation_leaves_membership_bit_identical():
    collection = collection_over_candidate_set(_candidate_set())
    before = membership_signature(collection)
    for operation in AGGREGATION_OPERATIONS:
        aggregate(collection, operation, key=lambda view: view.family)
    assert membership_signature(collection) == before
    # Aggregate over a candidate-set-containing collection too.
    wrapped = collection_containing_candidate_set(_candidate_set())
    wrapped_before = membership_signature(wrapped)
    aggregate(wrapped, "describe")
    assert membership_signature(wrapped) == wrapped_before


def test_aggregation_refuses_unknown_operations():
    collection = collection_over_candidate_set(_candidate_set())
    with pytest.raises(AggregationContractError):
        aggregate(collection, "synthesise")
    with pytest.raises(AggregationContractError):
        AggregationResult(
            operation="transform",
            derived={"x": 1},
            source_membership_signature="sig",
        )


def test_aggregation_results_carry_no_membership():
    collection = collection_over_candidate_set(_candidate_set())
    result = aggregate(collection, "count")
    assert not hasattr(result, "members")
    assert not isinstance(result, Collection)


# --- §13.3 projection -------------------------------------------------------


def test_projection_exposes_existing_information():
    findings = _trust_findings()
    collection = collection_over_findings("TRUST", findings)
    subjects = project(collection, "subject")
    assert subjects == ("plugin-a@1.0.0", "plugin-b@2.0.0")
    stances = project(collection, "stance")
    assert stances == ("POSITIVE", "NO_FINDING")
    assert PROJECTION_EXPOSURE_NOTE


def test_projection_refuses_unexposed_attributes_and_empty_projects_empty():
    collection = collection_over_findings("TRUST", _trust_findings())
    with pytest.raises(ProjectionContractError):
        project(collection, "nonexistent_attribute")
    empty = empty_collection()
    assert project(empty, "subject") == ()


# --- empty-set rule (AC-0106-12 unit side) ---------------------------------


def test_empty_collection_is_first_class_and_never_fabricates():
    empty = empty_collection("view over nothing")
    assert collection_result_semantics(empty) is CollectionResultSemantics.EMPTY_RESULT
    assert membership_signature(empty) == membership_signature(empty_collection())
    with pytest.raises(EmptyCollectionFabricationError):
        single_member(empty)
    with pytest.raises(EmptyCollectionFabricationError):
        assert_no_fabrication_from_empty(empty)
    assert EMPTY_SET_RULE_NOTE


def test_single_member_extraction_enforces_single_result():
    single = Collection(
        members=(member_from_reference("plugin-a@1.0.0", "CANDIDATE", "obj"),)
    )
    assert single_member(single).member_ref == "plugin-a@1.0.0"
    many = collection_over_candidate_set(_candidate_set())
    with pytest.raises(CollectionContractError):
        single_member(many)


def test_unrealised_candidate_sets_cannot_form_collections():
    unrealised = CandidateSet(lifecycle=CandidateSetLifecycle.UNREALISED)
    with pytest.raises(CollectionMembershipError):
        collection_over_candidate_set(unrealised)
    with pytest.raises(CollectionMembershipError):
        collection_containing_candidate_set(unrealised)


def test_collection_is_not_candidate_set_guard():
    wrapped = collection_containing_candidate_set(_candidate_set())
    assert_collection_is_not_candidate_set(wrapped)
    assert COLLECTION_IS_NOT_CANDIDATE_SET_NOTE
    with pytest.raises(CollectionContractError):
        assert_collection_is_not_candidate_set(_candidate_set())  # type: ignore[arg-type]


# --- §6A classification gate (AC-0106-16) ----------------------------------


def test_language_capability_classification_gate():
    assert classify_language_capability("collection views", "A_RUNTIME_ONLY") == "A_RUNTIME_ONLY"
    assert (
        classify_language_capability("collection literals", "B_EXISTING_CHORD_EXTENSION")
        == "B_EXISTING_CHORD_EXTENSION"
    )
    assert LANGUAGE_CAPABILITY_EVALUATION_ORDER == (
        "Runtime Only",
        "Existing Chord Extension",
        "New Chord Syntax",
    )
    assert LANGUAGE_CAPABILITY_CLASSES == (
        "A_RUNTIME_ONLY",
        "B_EXISTING_CHORD_EXTENSION",
        "C_NEW_CHORD_SYNTAX",
    )


def test_new_chord_syntax_adoption_is_refused():
    with pytest.raises(LanguageClassificationError) as excinfo:
        classify_language_capability("query grammar", "C_NEW_CHORD_SYNTAX")
    assert "separate authority disposition" in str(excinfo.value)
    assert NO_SYNTAX_ADOPTED_NOTE in str(excinfo.value)


def test_no_chord_syntax_is_adopted():
    assert QUERY_SYNTAX_ADOPTED is False
    assert_no_chord_syntax_adopted()


def test_classification_rejects_unratified_evaluation_order():
    with pytest.raises(LanguageClassificationError):
        classify_language_capability(
            "collection views",
            "A_RUNTIME_ONLY",
            evaluated_order=("New Chord Syntax", "Runtime Only"),
        )


# --- §10 operator semantics (AC-0106-8 unit side) --------------------------


def _count_operator() -> QueryOperator:
    return QueryOperator(
        name="count_refs",
        description="illustrative operator: count consumed references",
        semantics=lambda payload: f"refs={len(payload)}",
    )


def test_operator_interpretation_is_deterministic():
    operator = register_query_operator(_count_operator())
    first = interpret_operator(operator, ("a", "b"))
    second = interpret_operator(operator, ("a", "b"))
    assert first.interpretation == second.interpretation == "refs=2"


def test_operator_stability_over_equivalent_inputs():
    operator = register_query_operator(_count_operator())
    assert operator_interpretation_stable(
        operator,
        [("a", "b"), ("b", "a"), tuple(sorted(("b", "a")))],
    )


def test_operators_may_not_redefine_protected_concepts():
    for term in ("Filtering", "Selection", "Resolution", "Matching"):
        with pytest.raises(OperatorSemanticsError):
            QueryOperator(
                name=term,
                description="usurping operator",
                semantics=lambda payload: "x",
            )
        with pytest.raises(OperatorSemanticsError):
            register_query_operator(
                QueryOperator(
                    name=term,
                    description="usurping operator",
                    semantics=lambda payload: "x",
                )
            )


def test_operator_semantics_must_be_callable_and_string_valued():
    with pytest.raises(OperatorSemanticsError):
        QueryOperator(name="bad", description="d", semantics="not-callable")  # type: ignore[arg-type]
    operator = QueryOperator(name="empty", description="d", semantics=lambda payload: "")
    with pytest.raises(OperatorSemanticsError):
        interpret_operator(operator, ("a",))


# --- §14.4 vocabulary entry (AC-0106-15) -----------------------------------


def test_vocabulary_entries_record_ownership():
    assert set(ADR_0106_VOCABULARY_ENTRIES) == {
        "Collection",
        "Traversal",
        "Aggregation",
        "Operator",
        "Grammar",
        "Query Surface",
    }
    assert all(owner == "ADR-0106" for owner in ADR_0106_VOCABULARY_ENTRIES.values())
    for term, owner in ADR_0106_VOCABULARY_ENTRIES.items():
        assert vocabulary_term_owner(term) == owner


def test_protected_concept_terms_remain_with_their_governing_adrs():
    assert ADR_0099_PROTECTED_CONCEPT_TERMS["Filtering"] == "ADR-0103"
    assert ADR_0099_PROTECTED_CONCEPT_TERMS["Selection"] == "ADR-0104"
    assert ADR_0099_PROTECTED_CONCEPT_TERMS["Resolution"] == "ADR-0104"
    assert ADR_0099_PROTECTED_CONCEPT_TERMS["Trust Evaluation"] == "ADR-0105"
    for term, owner in ADR_0099_PROTECTED_CONCEPT_TERMS.items():
        assert vocabulary_term_owner(term) == owner


def test_unknown_vocabulary_terms_raise_loudly():
    with pytest.raises(VocabularyReconciliationError):
        vocabulary_term_owner("Projection")


def test_parallel_vocabulary_is_refused():
    with pytest.raises(VocabularyReconciliationError):
        assert_no_parallel_vocabulary("Filtering", "ADR-0106")
    assert assert_no_parallel_vocabulary("Filtering", "ADR-0103") == "ADR-0103"
    assert assert_no_parallel_vocabulary("Collection", "ADR-0106") == "ADR-0106"


# --- §13.2 expression-only surfaces (AC-0106-2 unit side) ------------------


def test_query_surface_expression_only_guard():
    surface = QuerySurface(
        surface_id="identity-query",
        concept_family="IDENTITY",
        purpose="express and inspect identity concepts",
    )
    assert_query_surface_is_expression_only(surface)
    with pytest.raises(QuerySurfaceMutationError):
        assert_query_surface_is_expression_only(
            QuerySurface(
                surface_id="registrar",
                concept_family="IDENTITY",
                purpose="register identities",
            )
        )


# --- §12 read-through to ADR-0105 data (AC-0106-10) ------------------------


def test_collections_read_through_adr_0105_findings_without_altering_them():
    findings = _trust_findings()
    before = (
        (finding.subject, finding.stance, finding.basis) for finding in findings
    )
    snapshot = list(before)
    collection = collection_over_findings("TRUST", findings)
    assert project(collection, "subject") == ("plugin-a@1.0.0", "plugin-b@2.0.0")
    after = [(finding.subject, finding.stance, finding.basis) for finding in findings]
    assert after == snapshot
    assert all(view.member is finding for view, finding in zip(collection.members, findings))


# --- §19D query evaluation records (AC-0106-11 unit side) ------------------


def test_query_evaluation_records_are_deterministic():
    collection = collection_over_candidate_set(_candidate_set())
    first = record_query_evaluation(collection, expression="all candidates")
    second = record_query_evaluation(collection, expression="all candidates")
    assert isinstance(first, QueryEvaluationRecord)
    assert first.evaluation_digest == second.evaluation_digest
    assert first.frozen_input is not None
    assert first.result_semantics is CollectionResultSemantics.COLLECTION_RESULT
    assert first.resolution_outcome is ResolutionOutcome.SUCCESSFUL_RESOLUTION
    assert first.ordering_policy_name == RUNTIME_ORDERING_POLICY_NAME


def test_query_evaluation_records_empty_collections_without_frozen_input():
    empty = empty_collection()
    record = record_query_evaluation(empty, expression="find nothing")
    assert record.frozen_input is None
    assert record.result_semantics is CollectionResultSemantics.EMPTY_RESULT
    assert record.resolution_outcome is ResolutionOutcome.NO_RESOLUTION
    assert any("empty collection" in note for note in record.notes)


def test_query_evaluation_records_partial_resolution():
    collection = collection_over_candidate_set(_candidate_set())
    record = record_query_evaluation(
        collection,
        expression="expect five",
        expected_count=5,
    )
    assert record.resolution_outcome is ResolutionOutcome.PARTIAL_RESOLUTION


def test_replay_of_query_evaluation_is_a_new_evaluation():
    collection = collection_over_candidate_set(_candidate_set())
    original = record_query_evaluation(collection, expression="all candidates")
    fresh, matches = replay_query_evaluation(original, collection)
    assert matches is True
    assert fresh is not original
    assert fresh.evaluation_digest == original.evaluation_digest


def test_replay_detects_changed_consumed_inputs():
    collection = collection_over_candidate_set(_candidate_set())
    original = record_query_evaluation(collection, expression="all candidates")
    changed = collection_over_candidate_set(
        realise_candidate_set(
            [Candidate(reference="plugin-d@3.0.0", basis="new basis")],
        )
    )
    fresh, matches = replay_query_evaluation(original, changed)
    assert matches is False
    assert fresh.evaluation_digest != original.evaluation_digest


def test_expression_only_query_evaluation_never_creates_members():
    collection = collection_over_candidate_set(_candidate_set())
    before = membership_signature(collection)
    record_query_evaluation(collection, expression="all candidates")
    traverse_ordered(collection)
    aggregate(collection, "count")
    project(collection, "basis")
    assert membership_signature(collection) == before
    assert len(collection.members) == 3