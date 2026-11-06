"""ECOS-CORE Stratum 5 — ADR-0106 dark tests.

Failure-path and determinism validation mandated by the Stratum 5 authority
commission:

- DT-0106-01  valid expression + valid collection → deterministic result
              set (ordered-traversal determinism; post-traversal leg proves
              ordered traversal is not frozen results).
- DT-0106-02  empty collection → empty collection preserved, no
              fabrication, replayable outcome; §19D frozen-input
              determinism and replay-as-new-evaluation.
- DT-0106-03  incompatible constraints → deterministic failure, replayable
              explanation, no fabricated candidate; result-semantics classes
              distinguishable.
- DT-0106-04  equivalent expressions → equivalent collection semantics and
              equivalent query identity; operator stability over equivalent
              inputs.

Covers the dark sides of AC-0106-2, 4, 6, 8, 11, 12, 13, 14, 16.
"""

from __future__ import annotations

import pytest
from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.collection_semantics import (
    EMPTY_SET_RULE_NOTE,
    CollectionResultSemantics,
    EmptyCollectionFabricationError,
    QueryEvaluationError,
    ResolutionOutcome,
    TraversalModel,
    aggregate,
    assert_no_fabrication_from_empty,
    classify_resolution_outcome,
    collection_containing_candidate_set,
    collection_over_candidate_set,
    collection_result_semantics,
    empty_collection,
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
    LanguageClassificationError,
    OperatorSemanticsError,
    QueryOperator,
    assert_no_chord_syntax_adopted,
    classify_language_capability,
    interpret_operator,
    operator_interpretation_stable,
)


def _candidates(*refs: str) -> list[Candidate]:
    return [Candidate(reference=ref, basis=f"basis for {ref}") for ref in refs]


def _collection(*refs: str):
    return collection_over_candidate_set(realise_candidate_set(_candidates(*refs)))


def _live_source(initial: tuple[str, ...], after_change: tuple[str, ...]):
    """A live view source whose underlying members change post-traversal."""
    state = {"refs": initial}

    def source():
        return _collection(*state["refs"])

    def change():
        state["refs"] = after_change

    return source, change


# --- DT-0106-01: deterministic ordered traversal; not frozen ---------------


def test_dt_0106_01_ordered_traversal_is_deterministic_across_runs():
    """Valid expression, valid collection → identical order across independent evaluations."""
    first = traverse_ordered(_collection("p-b@2", "p-a@1", "p-c@3"))
    second = traverse_ordered(_collection("p-b@2", "p-a@1", "p-c@3"))
    assert first.model is TraversalModel.ORDERED
    assert first.ordering_guaranteed is True
    assert first.visit_order == second.visit_order == ("p-a@1", "p-b@2", "p-c@3")

    # Mixed construction order does not matter: identity ordering holds.
    third = traverse_ordered(_collection("p-c@3", "p-b@2", "p-a@1"))
    assert third.visit_order == first.visit_order


def test_dt_0106_01_ordered_traversal_is_not_frozen_results():
    """Post-traversal changes to underlying data are reflected by a subsequent traversal."""
    source, change = _live_source(("p-a@1", "p-b@2"), ("p-c@3", "p-a@1"))

    before = traverse_ordered(source)
    assert before.visit_order == ("p-a@1", "p-b@2")

    change()
    after = traverse_ordered(source)
    assert after.visit_order == ("p-a@1", "p-c@3")

    # The first traversal's record is history, not a frozen collection: the
    # ordered model does not replay it or reconstruct it.
    assert before.visit_order != after.visit_order
    assert "not frozen results" in after.note

    # Unordered traversal likewise re-reads live members.
    unordered_after = traverse_unordered(source())
    assert set(unordered_after.visit_order) == {"p-a@1", "p-c@3"}


def test_dt_0106_01_unordered_model_makes_no_ordering_promise():
    """The unordered model is legitimate and distinct — and promises nothing."""
    result = traverse_unordered(_collection("p-a@1", "p-b@2"))
    assert result.ordering_guaranteed is False
    assert "ordering is not guaranteed" in result.note


# --- DT-0106-02: empty-set preservation; §19D determinism ------------------


def test_dt_0106_02_empty_collection_is_preserved_never_fabricated():
    """An empty result is a valid outcome; no path synthesises a member from it."""
    empty = empty_collection()
    assert collection_result_semantics(empty) is CollectionResultSemantics.EMPTY_RESULT
    assert classify_resolution_outcome(0) is ResolutionOutcome.NO_RESOLUTION

    with pytest.raises(EmptyCollectionFabricationError) as excinfo:
        single_member(empty)
    assert EMPTY_SET_RULE_NOTE in str(excinfo.value)

    with pytest.raises(EmptyCollectionFabricationError):
        assert_no_fabrication_from_empty(empty)

    # Projection and traversal over emptiness stay empty — never synthetic.
    assert project(empty, "anything") == ()
    assert traverse_ordered(empty).visit_order == ()
    assert traverse_unordered(empty).visit_order == ()

    # Aggregation over emptiness derives zero-information, not a member.
    count = aggregate(empty, "count")
    assert count.derived["count"] == 0
    assert membership_signature(empty) == membership_signature(empty_collection())


def test_dt_0106_02_recorded_input_determinism_and_frozen_inputs():
    """Same recorded inputs → same result; inputs frozen at consumption (§19D)."""
    collection = _collection("p-b@2", "p-a@1")
    first = record_query_evaluation(collection, expression="all candidates")
    second = record_query_evaluation(collection, expression="all candidates")
    assert first.evaluation_digest == second.evaluation_digest
    assert first.frozen_input is not None
    assert first.frozen_input.input_hash == second.frozen_input.input_hash
    assert first.frozen_input.payload == second.frozen_input.payload

    # Replay of a query evaluation is a new evaluation, not result
    # reconstruction: a fresh record is produced and inputs verify.
    fresh, matches = replay_query_evaluation(first, collection)
    assert matches is True
    assert fresh is not first
    assert fresh.evaluation_digest == first.evaluation_digest

    # Changed underlying members do not verify against the frozen inputs.
    changed = _collection("p-z@9")
    fresh_changed, mismatch = replay_query_evaluation(first, changed)
    assert mismatch is False
    assert fresh_changed.evaluation_digest != first.evaluation_digest


def test_dt_0106_02_empty_collections_record_no_frozen_input():
    empty = empty_collection()
    record = record_query_evaluation(empty, expression="find nothing")
    assert record.frozen_input is None
    assert record.consumed_refs == ()
    assert record.result_semantics is CollectionResultSemantics.EMPTY_RESULT
    assert record.resolution_outcome is ResolutionOutcome.NO_RESOLUTION
    assert any("no inputs consumed, none frozen" in note for note in record.notes)
    # Re-evaluation of the empty expression is deterministic.
    again = record_query_evaluation(empty, expression="find nothing")
    assert again.evaluation_digest == record.evaluation_digest


def test_dt_0106_02_expression_records_cannot_be_blank():
    with pytest.raises(QueryEvaluationError):
        record_query_evaluation(_collection("p-a@1"), expression="   ")


# --- DT-0106-03: incompatible constraints; distinguishable outcomes --------


def test_dt_0106_03_incompatible_constraints_fail_deterministically():
    """Contradictory collection expectations → deterministic failure, no fabrication.

    An expression demanding members that cannot exist resolves to the
    first-class empty outcome with a replayable recorded explanation; any
    attempt to extract a candidate from it is refused loudly.
    """
    # Incompatible constraint: expect 3 members from a collection that has none.
    record = record_query_evaluation(
        empty_collection(),
        expression="candidates matching incompatible constraints",
        expected_count=3,
    )
    assert record.result_semantics is CollectionResultSemantics.EMPTY_RESULT
    assert record.resolution_outcome is ResolutionOutcome.NO_RESOLUTION
    assert record.evaluation_digest == record_query_evaluation(
        empty_collection(),
        expression="candidates matching incompatible constraints",
        expected_count=3,
    ).evaluation_digest  # replayable explanation: identical digest

    # No fabricated candidate: extraction from the empty outcome is refused.
    with pytest.raises(EmptyCollectionFabricationError):
        single_member(empty_collection())

    # Partial resolution is also first-class: shortfall, not fabrication.
    partial = record_query_evaluation(
        _collection("p-a@1"),
        expression="expect four",
        expected_count=4,
    )
    assert partial.resolution_outcome is ResolutionOutcome.PARTIAL_RESOLUTION
    assert partial.result_semantics is CollectionResultSemantics.SINGLE_RESULT
    with pytest.raises(EmptyCollectionFabricationError):
        assert_no_fabrication_from_empty(empty_collection())


def test_dt_0106_03_result_semantics_classes_are_distinguishable():
    """All four collection result semantics and three resolution outcomes are explicit."""
    empty = empty_collection()
    single = _collection("p-a@1")
    wrapped = collection_containing_candidate_set(
        realise_candidate_set(_candidates("p-a@1", "p-b@2"))
    )
    expanded = _collection("p-a@1", "p-b@2", "p-c@3")

    semantics = {
        collection_result_semantics(empty),
        collection_result_semantics(single),
        collection_result_semantics(wrapped),
        collection_result_semantics(expanded),
    }
    assert semantics == {
        CollectionResultSemantics.EMPTY_RESULT,
        CollectionResultSemantics.SINGLE_RESULT,
        CollectionResultSemantics.CANDIDATE_SET,
        CollectionResultSemantics.COLLECTION_RESULT,
    }

    outcomes = {
        classify_resolution_outcome(0),
        classify_resolution_outcome(1, expected=4),
        classify_resolution_outcome(4, expected=4),
    }
    assert outcomes == {
        ResolutionOutcome.NO_RESOLUTION,
        ResolutionOutcome.PARTIAL_RESOLUTION,
        ResolutionOutcome.SUCCESSFUL_RESOLUTION,
    }


def test_dt_0106_03_realised_empty_candidate_sets_wrap_without_fabrication():
    empty_set = realise_candidate_set([])
    assert empty_set.lifecycle is CandidateSetLifecycle.REALISED_EMPTY
    wrapped = collection_containing_candidate_set(empty_set)
    assert collection_result_semantics(wrapped) is CollectionResultSemantics.CANDIDATE_SET
    # The wrapped empty set carries no candidates: the member view exposes
    # the (empty) set itself, and aggregation derives zero candidates.
    assert traverse_ordered(wrapped).visit_order == ("REALISED_EMPTY-candidate-set",)
    assert aggregate(wrapped, "count").derived["count"] == 1


# --- DT-0106-04: equivalence of expressions and operator stability ---------


def test_dt_0106_04_equivalent_expressions_yield_equivalent_semantics_and_identity():
    """Equivalent expressions → equivalent collection semantics + equivalent query identity."""
    expr_a = _collection("p-a@1", "p-b@2", "p-c@3")
    expr_b = _collection("p-c@3", "p-a@1", "p-b@2")

    assert collection_result_semantics(expr_a) is collection_result_semantics(expr_b)
    assert membership_signature(expr_a) == membership_signature(expr_b)

    record_a = record_query_evaluation(expr_a, expression="all candidates")
    record_b = record_query_evaluation(expr_b, expression="all candidates")
    assert record_a.evaluation_digest == record_b.evaluation_digest
    assert record_a.frozen_input is not None
    assert record_a.frozen_input.input_hash == record_b.frozen_input.input_hash


def test_dt_0106_04_operator_meanings_stable_over_equivalent_inputs():
    """The same operator over equivalent inputs yields the same interpretation (§10.2)."""
    operator = QueryOperator(
        name="describe_family",
        description="illustrative operator: describe the member family",
        semantics=lambda payload: f"family-count={len({f for f, _ in payload})}",
    )
    equivalent_payloads = [
        (("CANDIDATE", "a"), ("CANDIDATE", "b")),
        (("CANDIDATE", "b"), ("CANDIDATE", "a")),
        tuple(sorted((("CANDIDATE", "b"), ("CANDIDATE", "a")))),
    ]
    interpretations = {
        interpret_operator(operator, payload).interpretation
        for payload in equivalent_payloads
    }
    assert interpretations == {"family-count=1"}
    assert operator_interpretation_stable(operator, equivalent_payloads) is True


def test_dt_0106_04_divergent_operator_meanings_are_refused():
    import itertools

    counter = itertools.count()

    def unstable_semantics(payload):
        return f"n={next(counter)}"

    operator = QueryOperator(
        name="unstable",
        description="counter-based operator",
        semantics=unstable_semantics,
    )
    with pytest.raises(OperatorSemanticsError):
        operator_interpretation_stable(operator, [("a",), ("a",)])


# --- AC-0106-16 dark: §6A gate refuses syntax adoption ---------------------


def test_section_6a_gate_refuses_new_chord_syntax():
    with pytest.raises(LanguageClassificationError):
        classify_language_capability("canonical grammar", "C_NEW_CHORD_SYNTAX")
    assert_no_chord_syntax_adopted()


# --- AC-0106-2 dark: expression never creates or mutates -------------------


def test_expression_never_creates_destroy_or_mutate_objects():
    """Views cannot be fabricated from references; evaluation mutates nothing."""
    from chorais.execution.collection_semantics import CollectionMembershipError

    with pytest.raises(CollectionMembershipError):
        member_from_reference("plugin-ghost@9.9.9", "CANDIDATE", None)

    collection = _collection("p-a@1", "p-b@2")
    before = membership_signature(collection)
    record_query_evaluation(collection, expression="all candidates")
    traverse_ordered(collection)
    traverse_unordered(collection)
    aggregate(collection, "describe")
    project(collection, "basis")
    assert membership_signature(collection) == before
    assert len(collection.members) == 2
    assert all(view.member.reference in ("p-a@1", "p-b@2") for view in collection.members)