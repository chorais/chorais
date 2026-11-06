"""ECOS-CORE Stratum 3 — ADR-0104 resolution pipeline unit tests.

Covers acceptance criteria AC-0104-1…7, 9…13, 15, 17 of
CORE-D2-ADR-0104-ACCEPTANCE-CRITERIA.md (authority-mandated dark tests
DT-0104-01…03 / AC-0104-16 live in
``tests/dark/test_ecoscore_resolution_pipeline_dark.py``).
"""

from __future__ import annotations

import dataclasses

import pytest

from chorais.execution.admission_stage import (
    ADMISSION_CONCERN_ORDER,
    AdmissionResult,
    ConcernResult,
    AdmissionStageError,
    admit_candidate,
)
from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateIdentityError,
    CandidateSet,
    CandidateSetContractError,
    CandidateSetLifecycle,
    realise_candidate_set,
    validate_candidate_reference,
)
from chorais.execution.capability_matching import CandidatePossibility
from chorais.execution.plugin_admission import (
    FABRICATED_SOURCE_MARKERS,
    assert_fabrication_distinguishable,
    is_fabricated_source,
)
from chorais.execution.resolution_policy_contract import (
    DEFAULT_RESOLUTION_POLICY_CONTRACT,
    FALLBACK_ACTIVATION_CONDITIONS,
    GOVERNANCE_PRESERVATION_RULE,
    MANDATORY_CONSTRAINT_KINDS,
    NODE_DEFAULTS_ACTIVATION_CONDITIONS,
    PREFERRED_CONSTRAINT_KINDS,
    POLICY_LAYER_PRECEDENCE,
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
    TERMINAL_OUTCOME_EXECUTION_STOPPED,
    TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
    TERMINAL_OUTCOME_SCENA_FROZEN,
    VALID_TERMINAL_OUTCOMES,
    ConstraintClassification,
    ConstraintVocabularyError,
    GovernancePreservationBreach,
    LayerActivationViolation,
    ResolutionConstraint,
    ResolutionPolicyContract,
    ResolutionPolicyError,
    assert_defaults_do_not_override_intent,
    assert_fallback_activation,
    assert_fallback_within_governance,
    assert_mandatory_constraints_binding,
    assert_node_defaults_activation,
    assert_valid_terminal_outcome,
    classify_constraint,
)
from chorais.execution.resolution_stage import (
    ATTEMPT_RESOLVED,
    FAILURE_CLASS_NOT_ADMITTED,
    FAILURE_CLASS_NO_CANDIDATE,
    FAILURE_CLASS_PREREQUISITES_UNSATISFIED,
    FAILURE_CLASS_RESOLUTION_FAILURE,
    CandidateAttempt,
    FrozenOrderingViolation,
    ResolutionStageError,
    resolve_candidates,
    verify_resolution_record,
)
from chorais.execution.resource_contract import FilterResult
from chorais.execution.selection_stage import (
    INTENT_MODE_ABSENT,
    INTENT_MODE_EXPRESSED,
    INTENT_MODE_SILENT,
    SELECTION_LAYER_GOVERNANCE,
    SELECTION_LAYER_INTENT,
    SELECTION_LAYER_NODE_DEFAULTS,
    GovernanceAdmissibility,
    IntentDirective,
    SelectionStageError,
    select_candidate,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def make_candidates(*refs: str) -> tuple[Candidate, ...]:
    return tuple(Candidate(reference=ref, basis=f"provides capability via {ref}") for ref in refs)


def make_set(*refs: str) -> CandidateSet:
    return realise_candidate_set(make_candidates(*refs))


def admissible(*refs: str) -> GovernanceAdmissibility:
    """Admissibility over a set whose every ref is admissible (no exclusions)."""
    return GovernanceAdmissibility(admissible_refs=frozenset(refs))


def admissible_for(candidate_set: CandidateSet, *refs: str) -> GovernanceAdmissibility:
    """Admissibility with recorded exclusion reasons for the non-admissible refs."""
    return GovernanceAdmissibility(
        admissible_refs=frozenset(refs),
        exclusion_reasons={
            ref: f"governance-excluded: {ref}"
            for ref in candidate_set.frozen_ordering
            if ref not in refs
        },
    )


def expressed(*ranked: str) -> IntentDirective:
    return IntentDirective(mode=INTENT_MODE_EXPRESSED, policy="test policy", ranked_refs=ranked)


# ---------------------------------------------------------------------------
# AC-0104-15 — Resolution Policy Contract (authority-fixed artefact)
# ---------------------------------------------------------------------------


class TestPolicyContractConstants:
    def test_layer_precedence_is_authority_fixed(self) -> None:
        assert POLICY_LAYER_PRECEDENCE == ("governance", "intent", "node_defaults", "fallback")

    def test_governance_preservation_rule_uses_verbatim_authority_language(self) -> None:
        assert "MUST NOT" in GOVERNANCE_PRESERVATION_RULE
        assert "CANNOT" in GOVERNANCE_PRESERVATION_RULE
        assert "SHALL NOT" in GOVERNANCE_PRESERVATION_RULE
        assert "governance-approved candidate space" in GOVERNANCE_PRESERVATION_RULE
        assert "previously excluded by governance" in GOVERNANCE_PRESERVATION_RULE

    def test_constraint_vocabularies_match_authority_examples(self) -> None:
        assert MANDATORY_CONSTRAINT_KINDS == frozenset(
            {"trusted_provider", "approved_capability", "integrity_requirements", "admission_rules"}
        )
        assert PREFERRED_CONSTRAINT_KINDS == frozenset(
            {
                "local_preferred",
                "cheapest_preferred",
                "fastest_preferred",
                "lowest_latency_preferred",
            }
        )

    def test_layer_activation_conditions(self) -> None:
        assert NODE_DEFAULTS_ACTIVATION_CONDITIONS == frozenset(
            {
                "no_intent_expressed",
                "intent_is_silent",
                "intent_cannot_produce_deterministic_result",
            }
        )
        assert FALLBACK_ACTIVATION_CONDITIONS == frozenset(
            {"execution_cannot_continue", "no_valid_deterministic_outcome_reachable"}
        )

    def test_terminal_outcomes_are_all_equally_valid(self) -> None:
        assert VALID_TERMINAL_OUTCOMES == frozenset(
            {
                TERMINAL_OUTCOME_CANDIDATE_SELECTED,
                TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
                TERMINAL_OUTCOME_EXECUTION_STOPPED,
                TERMINAL_OUTCOME_SCENA_FROZEN,
            }
        )
        for outcome in VALID_TERMINAL_OUTCOMES:
            assert_valid_terminal_outcome(outcome=outcome)
        with pytest.raises(ResolutionPolicyError):
            assert_valid_terminal_outcome(outcome="SILENT_DEGRADATION")

    def test_contract_carrier_is_frozen(self) -> None:
        with pytest.raises(dataclasses.FrozenInstanceError):
            DEFAULT_RESOLUTION_POLICY_CONTRACT.source = "tampered"  # type: ignore[misc]

    def test_contract_carrier_rejects_precedence_rewrite(self) -> None:
        with pytest.raises(ResolutionPolicyError, match="authority-fixed"):
            ResolutionPolicyContract(
                policy_layer_precedence=("intent", "governance", "node_defaults", "fallback")
            )

    def test_contract_carrier_rejects_unknown_vocabulary(self) -> None:
        with pytest.raises(ConstraintVocabularyError):
            ResolutionPolicyContract(mandatory_constraint_kinds=frozenset({"trusted_provider", "magic"}))


class TestConstraintClassification:
    @pytest.mark.parametrize(
        "kind",
        ["trusted_provider", "approved_capability", "integrity_requirements", "admission_rules"],
    )
    def test_mandatory_kinds(self, kind: str) -> None:
        assert classify_constraint(kind) is ConstraintClassification.MANDATORY

    @pytest.mark.parametrize(
        "kind",
        ["local_preferred", "cheapest_preferred", "fastest_preferred", "lowest_latency_preferred"],
    )
    def test_preferred_kinds(self, kind: str) -> None:
        assert classify_constraint(kind) is ConstraintClassification.PREFERRED

    def test_unknown_kind_is_loudly_rejected(self) -> None:
        with pytest.raises(ConstraintVocabularyError, match="authority-controlled|Unknown"):
            classify_constraint("magic_constraint")

    def test_resolution_constraint_derives_classification(self) -> None:
        constraint = ResolutionConstraint(kind="trusted_provider", description="trusted only")
        assert classify_constraint(constraint.kind) is ConstraintClassification.MANDATORY
        with pytest.raises(ConstraintVocabularyError):
            ResolutionConstraint(kind="unclassified")


class TestLayerActivationGuards:
    def test_node_defaults_activate_without_intent(self) -> None:
        assert_node_defaults_activation(intent_present=False, intent_deterministic=None)

    def test_node_defaults_activate_with_silent_intent(self) -> None:
        assert_node_defaults_activation(intent_present=False, intent_deterministic=None)

    def test_node_defaults_activate_with_nondeterministic_intent(self) -> None:
        assert_node_defaults_activation(intent_present=True, intent_deterministic=None)
        assert_node_defaults_activation(intent_present=True, intent_deterministic=False)

    def test_node_defaults_never_activate_over_deterministic_intent(self) -> None:
        with pytest.raises(LayerActivationViolation, match="may not activate"):
            assert_node_defaults_activation(intent_present=True, intent_deterministic=True)

    def test_defaults_do_not_override_explicit_intent(self) -> None:
        assert_defaults_do_not_override_intent(intent_expressed=None, defaults_candidate_ref="c1")
        assert_defaults_do_not_override_intent(intent_expressed="", defaults_candidate_ref="c1")
        with pytest.raises(LayerActivationViolation, match="may not override explicit Intent"):
            assert_defaults_do_not_override_intent(
                intent_expressed="lowest cost", defaults_candidate_ref="c1"
            )

    def test_fallback_activation_conditions(self) -> None:
        for condition in FALLBACK_ACTIVATION_CONDITIONS:
            assert_fallback_activation(condition=condition)
        with pytest.raises(LayerActivationViolation, match="Unknown fallback activation"):
            assert_fallback_activation(condition="intent_was_mildly_inconvenient")

    def test_mandatory_constraints_binding_enforced(self) -> None:
        assert_mandatory_constraints_binding(
            candidate_ref="c1",
            satisfied={
                "trusted_provider": True,
                "approved_capability": True,
                "integrity_requirements": True,
                "admission_rules": True,
            },
        )
        with pytest.raises(GovernancePreservationBreach, match="binding through"):
            assert_mandatory_constraints_binding(
                candidate_ref="c1",
                satisfied={"trusted_provider": False},
            )

    def test_preferred_constraints_do_not_participate_in_binding_checks(self) -> None:
        with pytest.raises(ResolutionPolicyError, match="MANDATORY"):
            assert_mandatory_constraints_binding(
                candidate_ref="c1",
                satisfied={"local_preferred": False},
            )

    def test_fallback_within_governance_enforcement(self) -> None:
        assert_fallback_within_governance(
            governance_admissible=True, candidate_ref="c2", fallback_reason="progression"
        )
        with pytest.raises(GovernancePreservationBreach, match="MUST NOT, CANNOT and SHALL NOT"):
            assert_fallback_within_governance(
                governance_admissible=False, candidate_ref="c1", fallback_reason="progression"
            )


# ---------------------------------------------------------------------------
# AC-0104-3 / AC-0104-12 — Candidate Set lifecycle & identity validation
# ---------------------------------------------------------------------------


class TestCandidateSetLifecycle:
    def test_realisation_from_upstream_producer_output(self) -> None:
        # ADR-0102 producer output consumed verbatim (NR-2).
        possibilities = (
            CandidatePossibility(registry_object_identity="obj-a", provided_capability="search"),
            CandidatePossibility(registry_object_identity="obj-b", provided_capability="search"),
        )
        candidates = tuple(
            Candidate(
                reference=p.registry_object_identity,
                basis=f"provides {p.provided_capability}",
                origin=p.plugin_origin,
                traits=p.traits,
            )
            for p in possibilities
        )
        realised = realise_candidate_set(candidates, producer_evidence=("matching result",))
        assert realised.lifecycle is CandidateSetLifecycle.REALISED
        assert realised.frozen_ordering == ("obj-a", "obj-b")

    def test_realisation_from_resource_filter_output(self) -> None:
        # ADR-0103 producer output: remaining identities realised verbatim.
        filter_result = FilterResult(
            requirement_attribute="region",
            remaining_possibilities=("obj-a", "obj-c"),
            exclusions=("obj-b: region unconformant",),
        )
        realised = realise_candidate_set(
            make_candidates(*filter_result.remaining_possibilities),
            producer_evidence=filter_result.exclusions,
        )
        assert realised.frozen_ordering == ("obj-a", "obj-c")

    def test_realised_empty_is_first_class(self) -> None:
        realised = realise_candidate_set(())
        assert realised.lifecycle is CandidateSetLifecycle.REALISED_EMPTY
        assert realised.candidates == ()
        assert realised.frozen_ordering == ()

    def test_unrealised_carries_no_candidates(self) -> None:
        with pytest.raises(CandidateSetContractError, match="unrealised"):
            CandidateSet(
                lifecycle=CandidateSetLifecycle.UNREALISED,
                candidates=make_candidates("obj-a"),
                frozen_ordering=("obj-a",),
            )

    def test_realised_empty_rejects_candidates(self) -> None:
        with pytest.raises(CandidateSetContractError, match="realised-empty"):
            CandidateSet(
                lifecycle=CandidateSetLifecycle.REALISED_EMPTY,
                candidates=make_candidates("obj-a"),
                frozen_ordering=("obj-a",),
            )

    def test_realised_requires_candidates(self) -> None:
        with pytest.raises(CandidateSetContractError, match="no candidates"):
            CandidateSet(lifecycle=CandidateSetLifecycle.REALISED)

    def test_frozen_ordering_must_match_candidate_sequence(self) -> None:
        with pytest.raises(CandidateSetContractError, match="verbatim"):
            CandidateSet(
                lifecycle=CandidateSetLifecycle.REALISED,
                candidates=make_candidates("obj-a", "obj-b"),
                frozen_ordering=("obj-b", "obj-a"),
            )

    def test_candidate_set_is_immutable(self) -> None:
        realised = make_set("obj-a", "obj-b")
        with pytest.raises(dataclasses.FrozenInstanceError):
            realised.frozen_ordering = ("obj-b", "obj-a")  # type: ignore[misc]
        with pytest.raises(dataclasses.FrozenInstanceError):
            realised.lifecycle = CandidateSetLifecycle.UNREALISED  # type: ignore[misc]


class TestCandidateIdentityValidation:
    @pytest.mark.parametrize("bad", ["", "   ", None])
    def test_empty_references_rejected(self, bad: object) -> None:
        with pytest.raises(CandidateIdentityError, match="non-empty"):
            validate_candidate_reference(bad)  # type: ignore[arg-type]

    def test_fabricated_marker_rejected(self) -> None:
        assert FABRICATED_SOURCE_MARKERS == ("runtime_hub_fallback",)
        assert is_fabricated_source("runtime_hub_fallback")
        with pytest.raises(CandidateIdentityError, match="fabricated source marker"):
            validate_candidate_reference("runtime_hub_fallback")
        with pytest.raises(CandidateIdentityError, match="fabricated source marker"):
            make_candidates("runtime_hub_fallback")

    def test_embedded_fabricated_marker_rejected(self) -> None:
        # §13.4 distinguishability: an exact-match-only detector would admit a
        # reference that merely embeds the fabricated marker in a longer
        # identity. Detection is marker-substring based.
        assert is_fabricated_source("runtime_hub_fallback:acme.tools@1.2.0") is True
        with pytest.raises(CandidateIdentityError, match="fabricated source marker"):
            validate_candidate_reference("runtime_hub_fallback:acme.tools@1.2.0")
        with pytest.raises(CandidateIdentityError, match="fabricated source marker"):
            make_candidates("runtime_hub_fallback:acme.tools@1.2.0")

    def test_detection_machinery_retained_unchanged(self) -> None:
        # AC-0104-9: fabrication-distinguishability machinery is retained.
        assert is_fabricated_source("runtime_hub_fallback") is True
        assert is_fabricated_source("obj-a") is False
        with pytest.raises(Exception, match="fabricated"):
            assert_fabrication_distinguishable("runtime_hub_fallback")


# ---------------------------------------------------------------------------
# AC-0104-1 / AC-0104-17 — Selection
# ---------------------------------------------------------------------------


class TestSelection:
    def _run(self, intent: IntentDirective, **kwargs: object) -> object:
        return select_candidate(
            make_set("obj-a", "obj-b", "obj-c"),
            governance=kwargs.get(
                "governance", admissible("obj-a", "obj-b", "obj-c")  # type: ignore[arg-type]
            ),
            intent=intent,
            node_default_ref=kwargs.get("node_default_ref"),  # type: ignore[arg-type]
        )

    def test_intent_selects_highest_ranked_admissible(self) -> None:
        result = select_candidate(
            make_set("obj-a", "obj-b", "obj-c"),
            governance=admissible("obj-a", "obj-b", "obj-c"),
            intent=expressed("obj-c", "obj-a"),
        )
        assert result.selected_ref == "obj-c"
        assert result.selection_layer == SELECTION_LAYER_INTENT
        assert result.fallback_eligible is False

    def test_intent_ranking_confined_to_admissible_set(self) -> None:
        candidate_set = make_set("obj-a", "obj-b", "obj-c")
        result = select_candidate(
            candidate_set,
            governance=admissible_for(candidate_set, "obj-a", "obj-b"),
            intent=expressed("obj-c", "obj-b"),
        )
        # obj-c is governance-excluded: intent selects the highest-ranked
        # *admissible* candidate — governance precedes intent.
        assert result.selected_ref == "obj-b"

    def test_intent_failure_leaves_fallback_eligible(self) -> None:
        candidate_set = make_set("obj-a", "obj-b", "obj-c")
        result = select_candidate(
            candidate_set,
            governance=admissible_for(candidate_set, "obj-a", "obj-b"),
            intent=expressed("obj-c"),
        )
        assert result.selected_ref is None
        assert result.fallback_eligible is True
        assert "intent failed" in " ".join(result.evidence)

    def test_governance_exclusions_require_reasons(self) -> None:
        with pytest.raises(SelectionStageError, match="exclusion reason"):
            select_candidate(
                make_set("obj-a", "obj-b"),
                governance=GovernanceAdmissibility(admissible_refs=frozenset({"obj-a"})),
                intent=expressed("obj-a"),
            )

    def test_governance_empty_set_is_terminal(self) -> None:
        result = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=GovernanceAdmissibility(
                admissible_refs=frozenset(),
                exclusion_reasons={"obj-a": "untrusted provider", "obj-b": "unapproved capability"},
            ),
            intent=expressed("obj-a"),
        )
        assert result.selection_layer == SELECTION_LAYER_GOVERNANCE
        assert result.selected_ref is None
        assert result.fallback_eligible is False, (
            "fallback is not eligible when the governance-approved candidate "
            "space is empty: fallback cannot admit excluded candidates"
        )

    def test_node_defaults_activate_for_absent_intent(self) -> None:
        result = self._run(IntentDirective(mode=INTENT_MODE_ABSENT), node_default_ref="obj-b")  # type: ignore[arg-type]
        assert result.selected_ref == "obj-b"  # type: ignore[attr-defined]
        assert result.selection_layer == SELECTION_LAYER_NODE_DEFAULTS  # type: ignore[attr-defined]

    def test_node_defaults_activate_for_silent_intent(self) -> None:
        result = self._run(IntentDirective(mode=INTENT_MODE_SILENT), node_default_ref="obj-a")  # type: ignore[arg-type]
        assert result.selected_ref == "obj-a"  # type: ignore[attr-defined]

    def test_node_defaults_activate_for_nondeterministic_intent(self) -> None:
        result = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=IntentDirective(mode=INTENT_MODE_EXPRESSED, policy="cheapest"),
            node_default_ref="obj-a",
        )
        assert result.selected_ref == "obj-a"
        assert "intent_cannot_produce_deterministic_result" in " ".join(result.evidence)

    def test_node_defaults_confined_to_admissible_set(self) -> None:
        candidate_set = make_set("obj-a", "obj-b")
        result = select_candidate(
            candidate_set,
            governance=admissible_for(candidate_set, "obj-a"),
            intent=IntentDirective(mode=INTENT_MODE_ABSENT),
            node_default_ref="obj-b",
        )
        assert result.selected_ref is None
        assert result.fallback_eligible is True

    def test_no_intent_no_default_leaves_fallback_eligible(self) -> None:
        result = self._run(IntentDirective(mode=INTENT_MODE_ABSENT))  # type: ignore[arg-type]
        assert result.selected_ref is None  # type: ignore[attr-defined]
        assert result.fallback_eligible is True  # type: ignore[attr-defined]

    def test_ambiguous_intent_ranking_rejected(self) -> None:
        with pytest.raises(SelectionStageError, match="deterministically"):
            IntentDirective(
                mode=INTENT_MODE_EXPRESSED,
                ranked_refs=("obj-a", "obj-a"),
            )

    def test_selection_over_unrealised_set_rejected(self) -> None:
        with pytest.raises(CandidateSetContractError, match="unrealised"):
            select_candidate(
                CandidateSet(lifecycle=CandidateSetLifecycle.UNREALISED),
                governance=admissible("obj-a"),
                intent=expressed("obj-a"),
            )

    def test_selection_over_realised_empty_set(self) -> None:
        result = select_candidate(
            realise_candidate_set(()),
            governance=admissible(),
            intent=expressed("obj-a"),
        )
        assert result.selection_layer == SELECTION_LAYER_GOVERNANCE
        assert result.fallback_eligible is False

    def test_selection_is_deterministic_double_run(self) -> None:
        candidate_set = make_set("obj-a", "obj-b", "obj-c")
        first = select_candidate(
            candidate_set,
            governance=admissible_for(candidate_set, "obj-a", "obj-b"),
            intent=expressed("obj-b", "obj-a"),
        )
        second = select_candidate(
            candidate_set,
            governance=admissible_for(candidate_set, "obj-a", "obj-b"),
            intent=expressed("obj-b", "obj-a"),
        )
        assert first == second  # AC-0104-1: equivalent inputs, equivalent outcome

    def test_caller_supplied_policy_variant_rejected(self) -> None:
        with pytest.raises(ResolutionPolicyError, match="authority-fixed"):
            select_candidate(
                make_set("obj-a"),
                governance=admissible("obj-a"),
                intent=expressed("obj-a"),
                policy_contract=ResolutionPolicyContract(),  # not the defaulted singleton identity
            )


# ---------------------------------------------------------------------------
# AC-0104-2 / AC-0104-4…7 / AC-0104-13 — Resolution
# ---------------------------------------------------------------------------


class TestResolution:
    def test_selected_candidate_resolves(self) -> None:
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b"),
            select_candidate(
                make_set("obj-a", "obj-b"),
                governance=admissible("obj-a", "obj-b"),
                intent=expressed("obj-b"),
            ),
        )
        assert outcome.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
        assert outcome.resolved_candidate == "obj-b"
        assert outcome.record.attempts == (
            CandidateAttempt(
                candidate_ref="obj-b", attempt_index=0, result=ATTEMPT_RESOLVED,
                detail="resolved (selection-backed)",
            ),
        )
        assert verify_resolution_record(outcome.record) == ()

    def test_fallback_recovers_alternative_governance_compliant_candidate(self) -> None:
        # AC-0104-4 + DT-0104-01 shape at unit level: the intent-selected
        # candidate fails candidate-level resolution; progression selects an
        # alternative within the governance-approved candidate space.
        selection = select_candidate(
            make_set("obj-a", "obj-b", "obj-c"),
            governance=admissible("obj-a", "obj-b", "obj-c"),
            intent=expressed("obj-a", "obj-b"),
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b", "obj-c"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing")},
        )
        assert outcome.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
        assert outcome.resolved_candidate == "obj-b"
        assert outcome.record.attempts[0].result == FAILURE_CLASS_PREREQUISITES_UNSATISFIED
        assert outcome.record.attempts[1].result == ATTEMPT_RESOLVED
        assert "governance preserved" in outcome.record.replayable_reason

    def test_single_candidate_failure_does_not_declare_resolution_failure(self) -> None:
        selection = select_candidate(
            make_set("obj-a", "obj-b", "obj-c"),
            governance=admissible("obj-a", "obj-b", "obj-c"),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b", "obj-c"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed")},
        )
        assert outcome.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
        assert outcome.resolved_candidate == "obj-b"

    def test_exhaustion_declares_no_valid_candidate(self) -> None:
        # AC-0104-4 + DT-0104-03 shape: resolution failure only on exhaustion.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a", "obj-b"),
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b"),
            selection,
            candidate_failures={
                "obj-a": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing"),
                "obj-b": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
            },
        )
        assert outcome.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE
        assert outcome.resolved_candidate is None
        assert len(outcome.record.attempts) == 2
        assert "candidate set exhausted" in outcome.record.replayable_reason
        assert verify_resolution_record(outcome.record) == ()

    def test_governance_eliminated_set_stops_execution(self) -> None:
        # DT-0104-02 shape: only governance-violating candidates exist.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=GovernanceAdmissibility(
                admissible_refs=frozenset(),
                exclusion_reasons={"obj-a": "untrusted", "obj-b": "unapproved"},
            ),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(make_set("obj-a", "obj-b"), selection)
        assert outcome.outcome == TERMINAL_OUTCOME_EXECUTION_STOPPED
        assert outcome.resolved_candidate is None
        assert "MUST NOT, CANNOT and SHALL NOT" in outcome.record.replayable_reason
        assert verify_resolution_record(outcome.record) == ()

    def test_realised_empty_resolves_to_no_valid_candidate(self) -> None:
        selection = select_candidate(
            realise_candidate_set(()), governance=admissible(), intent=expressed("obj-a")
        )
        outcome = resolve_candidates(realise_candidate_set(()), selection)
        assert outcome.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE

    def test_mid_stage_refresh_is_rejected(self) -> None:
        # AC-0104-2: the frozen ordering is a replay input; a changed set is a
        # new execution input, never an in-place mutation.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a"),
        )
        with pytest.raises(FrozenOrderingViolation, match="new execution input"):
            resolve_candidates(
                make_set("obj-a", "obj-b", "obj-c"),
                selection,
            )

    def test_unknown_failure_class_rejected(self) -> None:
        selection = select_candidate(
            make_set("obj-a"), governance=admissible("obj-a"), intent=expressed("obj-a")
        )
        with pytest.raises(ResolutionStageError, match="failure class"):
            resolve_candidates(
                make_set("obj-a"),
                selection,
                candidate_failures={"obj-a": ("MYSTERY_CLASS", "bogus")},
            )

    def test_all_failure_classes_are_first_class_outcome_values(self) -> None:
        # AC-0104-5: each §11 failure class recorded as an attempt value.
        selection = select_candidate(
            make_set("obj-a", "obj-b", "obj-c", "obj-d"),
            governance=admissible("obj-a", "obj-b", "obj-c", "obj-d"),
            intent=IntentDirective(mode=INTENT_MODE_ABSENT),
            node_default_ref="obj-a",
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b", "obj-c", "obj-d"),
            selection,
            candidate_failures={
                "obj-a": (FAILURE_CLASS_NO_CANDIDATE, "entry vanished"),
                "obj-b": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq missing"),
                "obj-c": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
                "obj-d": (FAILURE_CLASS_NOT_ADMITTED, "admission evidence negative"),
            },
        )
        assert outcome.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE
        recorded = [attempt.result for attempt in outcome.record.attempts]
        assert recorded == [
            FAILURE_CLASS_NO_CANDIDATE,
            FAILURE_CLASS_PREREQUISITES_UNSATISFIED,
            FAILURE_CLASS_RESOLUTION_FAILURE,
            FAILURE_CLASS_NOT_ADMITTED,
        ]

    def test_record_is_replayable_and_verifiable(self) -> None:
        # AC-0104-6/7: ordered per-candidate progression recorded; verify-
        # equality without re-execution; tampering is detected.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "failed")},
        )
        assert [a.attempt_index for a in outcome.record.attempts] == [0, 1]
        assert verify_resolution_record(outcome.record) == ()

        tampered = dataclasses.replace(
            outcome.record,
            attempts=(
                CandidateAttempt(
                    candidate_ref="obj-a",
                    attempt_index=1,
                    result=FAILURE_CLASS_RESOLUTION_FAILURE,
                    detail="failed",
                ),
            ),
        )
        violations = verify_resolution_record(tampered)
        assert any("attempt_index" in v for v in violations)

        # A governance-excluded attempted candidate is a preservation breach.
        tampered2 = dataclasses.replace(
            outcome.record,
            attempts=(
                CandidateAttempt(
                    candidate_ref="obj-ghost",
                    attempt_index=0,
                    result=ATTEMPT_RESOLVED,
                    detail="fabricated",
                ),
            ),
        )
        assert any("Governance Preservation Rule" in v for v in verify_resolution_record(tampered2))

    def test_record_reconstructable_offline(self) -> None:
        # AC-0104-13: the record carries sufficient frozen decision inputs.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(
            make_set("obj-a", "obj-b"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "failed")},
        )
        record = outcome.record
        assert record.frozen_ordering == ("obj-a", "obj-b")
        assert record.admissible_set == ("obj-a", "obj-b")
        assert record.selection_layer == SELECTION_LAYER_INTENT
        assert record.selection_evidence == selection.evidence
        assert record.policy_contract is DEFAULT_RESOLUTION_POLICY_CONTRACT
        # Offline reconstruction: outcome derivable from record fields alone.
        assert record.resolved_candidate == "obj-b"
        assert record.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
        assert record.replayable_reason != ""

    def test_resolution_is_deterministic_double_run(self) -> None:
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a"),
        )
        first = resolve_candidates(
            make_set("obj-a", "obj-b"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "failed")},
        )
        second = resolve_candidates(
            make_set("obj-a", "obj-b"),
            selection,
            candidate_failures={"obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "failed")},
        )
        assert first == second  # AC-0104-1

    def test_caller_supplied_policy_variant_rejected(self) -> None:
        selection = select_candidate(
            make_set("obj-a"), governance=admissible("obj-a"), intent=expressed("obj-a")
        )
        with pytest.raises(ResolutionPolicyError, match="authority-fixed"):
            resolve_candidates(
                make_set("obj-a"),
                selection,
                policy_contract=ResolutionPolicyContract(),
            )


# ---------------------------------------------------------------------------
# AC-0104-10 / AC-0104-11 — Admission
# ---------------------------------------------------------------------------


def passing_concerns() -> dict[str, ConcernResult]:
    return {
        concern: ConcernResult(concern=concern, passed=True, reason="ok")
        for concern in ADMISSION_CONCERN_ORDER
    }


class TestAdmission:
    def _selection(self) -> object:
        return select_candidate(
            make_set("obj-a"), governance=admissible("obj-a"), intent=expressed("obj-a")
        )

    def test_all_concerns_pass_admits(self) -> None:
        selection = self._selection()  # type: ignore[operator]
        outcome = resolve_candidates(make_set("obj-a"), selection)  # type: ignore[arg-type]
        result = admit_candidate(outcome, passing_concerns())
        assert result.admitted is True
        assert result.short_circuited_at is None
        assert result.failure_class is None
        assert len(result.concern_results) == 5

    @pytest.mark.parametrize("failing_index", range(5))
    def test_short_circuit_at_each_concern(self, failing_index: int) -> None:
        selection = self._selection()  # type: ignore[operator]
        outcome = resolve_candidates(make_set("obj-a"), selection)  # type: ignore[arg-type]
        concerns = passing_concerns()
        failed_concern = ADMISSION_CONCERN_ORDER[failing_index]
        concerns[failed_concern] = ConcernResult(
            concern=failed_concern, passed=False, reason="evidence negative"
        )
        result = admit_candidate(outcome, concerns)
        assert result.admitted is False
        assert result.short_circuited_at == failed_concern
        assert result.failure_class == FAILURE_CLASS_NOT_ADMITTED
        evaluated = [c.concern for c in result.concern_results if c.reason != "NOT_EVALUATED"]
        assert evaluated == list(ADMISSION_CONCERN_ORDER[: failing_index + 1])
        not_evaluated = [c for c in result.concern_results if c.reason == "NOT_EVALUATED"]
        assert [c.concern for c in not_evaluated] == list(ADMISSION_CONCERN_ORDER[failing_index + 1 :])

    def test_gap_in_concern_results_rejected(self) -> None:
        selection = self._selection()  # type: ignore[operator]
        outcome = resolve_candidates(make_set("obj-a"), selection)  # type: ignore[arg-type]
        concerns = passing_concerns()
        del concerns[ADMISSION_CONCERN_ORDER[1]]  # gap before any failure
        with pytest.raises(AdmissionStageError, match="without gaps"):
            admit_candidate(outcome, concerns)

    def test_misplaced_concern_rejected(self) -> None:
        selection = self._selection()  # type: ignore[operator]
        outcome = resolve_candidates(make_set("obj-a"), selection)  # type: ignore[arg-type]
        concerns = passing_concerns()
        concerns[ADMISSION_CONCERN_ORDER[0]] = ConcernResult(
            concern=ADMISSION_CONCERN_ORDER[1], passed=True
        )
        with pytest.raises(AdmissionStageError, match="canonical order"):
            admit_candidate(outcome, concerns)

    def test_admission_follows_resolution(self) -> None:
        # AC-0104-11 (NR-4): a non-selected resolution has nothing to admit.
        selection = select_candidate(
            make_set("obj-a", "obj-b"),
            governance=GovernanceAdmissibility(
                admissible_refs=frozenset(),
                exclusion_reasons={"obj-a": "untrusted", "obj-b": "unapproved"},
            ),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(make_set("obj-a", "obj-b"), selection)
        with pytest.raises(ResolutionStageError, match="Admission follows Resolution"):
            admit_candidate(outcome, passing_concerns())

    def test_admitted_result_cannot_short_circuit(self) -> None:
        with pytest.raises(AdmissionStageError, match="short-circuit"):
            AdmissionResult(
                admitted=True,
                concern_results=tuple(passing_concerns().values()),
                short_circuited_at="trust",
                failure_class=None,
                evidence=(),
            )

    def test_trust_concern_consumed_as_external_evidence_only(self) -> None:
        # AC-0104-10 (NR-8): the trust concern result is received evidence;
        # the stage records it and performs no trust evaluation of its own.
        selection = self._selection()  # type: ignore[operator]
        outcome = resolve_candidates(make_set("obj-a"), selection)  # type: ignore[arg-type]
        concerns = passing_concerns()
        concerns["trust"] = ConcernResult(concern="trust", passed=True, reason="external trust evidence")
        result = admit_candidate(outcome, concerns)
        assert any("concern 'trust': PASS (external trust evidence)" in e for e in result.evidence)

    def test_end_to_end_pipeline(self) -> None:
        # Golden-shape happy path: ADR-0102 matching → ADR-0103 filtering →
        # realisation → selection → resolution → admission.
        possibilities = (
            CandidatePossibility(registry_object_identity="obj-a", provided_capability="search"),
            CandidatePossibility(registry_object_identity="obj-b", provided_capability="search"),
        )
        candidates = tuple(
            Candidate(reference=p.registry_object_identity, basis=f"provides {p.provided_capability}")
            for p in possibilities
        )
        filtered = FilterResult(
            requirement_attribute="region",
            remaining_possibilities=("obj-a", "obj-b"),
            exclusions=(),
        )
        realised = realise_candidate_set(
            [c for c in candidates if c.reference in filtered.remaining_possibilities],
            producer_evidence=filtered.exclusions,
        )
        selection = select_candidate(
            realised,
            governance=admissible("obj-a", "obj-b"),
            intent=expressed("obj-a"),
        )
        outcome = resolve_candidates(realised, selection)
        result = admit_candidate(outcome, passing_concerns())
        assert result.admitted is True
        assert outcome.resolved_candidate == "obj-a"