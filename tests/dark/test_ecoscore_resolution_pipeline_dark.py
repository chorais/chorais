"""ECOS-CORE Stratum 3 — ADR-0104 resolution pipeline dark tests.

Authority-mandated dark tests DT-0104-01…03 (AD-ECOS-CORE-OQ7-01 Decision B
validation requirement; AC-0104-16) plus boundary darks for the resolution
pipeline (lifecycle, frozen ordering, fabrication refusal, admission misuse,
policy tampering, governance preservation enforcement).
"""

from __future__ import annotations

import dataclasses

import pytest

from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateIdentityError,
    CandidateSet,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.resolution_policy_contract import (
    DEFAULT_RESOLUTION_POLICY_CONTRACT,
    GOVERNANCE_PRESERVATION_RULE,
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
    TERMINAL_OUTCOME_EXECUTION_STOPPED,
    TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
    GovernancePreservationBreach,
    ResolutionPolicyError,
    assert_fallback_within_governance,
)
from chorais.execution.resolution_stage import (
    FAILURE_CLASS_PREREQUISITES_UNSATISFIED,
    FAILURE_CLASS_RESOLUTION_FAILURE,
    FrozenOrderingViolation,
    resolve_candidates,
    verify_resolution_record,
)
from chorais.execution.selection_stage import (
    GovernanceAdmissibility,
    IntentDirective,
    SelectionStageError,
    select_candidate,
)

from tests.unit.test_ecoscore_resolution_pipeline import (  # type: ignore[import-not-found]
    expressed,
    make_set,
)


# ---------------------------------------------------------------------------
# DT-0104-01 — Intent fails. Fallback succeeds. Governance preserved.
# ---------------------------------------------------------------------------


def test_dt_0104_01_intent_fails_fallback_succeeds_governance_preserved() -> None:
    candidate_set = make_set("obj-a", "obj-b", "obj-c")
    # Governance: trusted providers only → admissible {obj-b, obj-c}; obj-a excluded.
    governance = GovernanceAdmissibility(
        admissible_refs=frozenset({"obj-b", "obj-c"}),
        exclusion_reasons={"obj-a": "untrusted provider"},
    )
    # Intent: lowest cost → ranked [obj-a, obj-b]; obj-a is governance-excluded.
    intent = IntentDirective(mode="expressed", policy="lowest cost", ranked_refs=("obj-a", "obj-b"))
    selection = select_candidate(candidate_set, governance=governance, intent=intent)
    assert selection.selected_ref == "obj-b", "intent selects within the admissible set only"

    # The intent-selected candidate fails candidate-level resolution: intent fails.
    outcome = resolve_candidates(
        candidate_set,
        selection,
        candidate_failures={"obj-b": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing")},
    )
    # Fallback succeeds: an alternative governance-compliant candidate selected.
    assert outcome.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
    assert outcome.resolved_candidate == "obj-c"
    assert outcome.resolved_candidate in selection.admissible_set, (
        "Governance Preservation Rule: the fallback candidate remains within "
        "the governance-approved candidate space"
    )
    # Enforcement double-check: the fallback candidate passes the governance
    # admissible-set predicate; a governance-excluded candidate cannot.
    assert_fallback_within_governance(
        governance_admissible=True, candidate_ref="obj-c", fallback_reason="DT-0104-01"
    )
    with pytest.raises(GovernancePreservationBreach):
        assert_fallback_within_governance(
            governance_admissible=False, candidate_ref="obj-a", fallback_reason="DT-0104-01"
        )
    # Deterministic audit trail: the record verifies and carries the progression.
    assert verify_resolution_record(outcome.record) == ()
    results = [(a.candidate_ref, a.result) for a in outcome.record.attempts]
    assert results == [
        ("obj-b", FAILURE_CLASS_PREREQUISITES_UNSATISFIED),
        ("obj-c", "RESOLVED"),
    ]


# ---------------------------------------------------------------------------
# DT-0104-02 — Fallback succeeds only by violating governance → stopped.
# ---------------------------------------------------------------------------


def test_dt_0104_02_governance_violating_fallback_stops_execution() -> None:
    candidate_set = make_set("obj-a", "obj-b")
    # Governance excludes every candidate: trusted providers only, none trusted.
    governance = GovernanceAdmissibility(
        admissible_refs=frozenset(),
        exclusion_reasons={"obj-a": "untrusted provider", "obj-b": "untrusted provider"},
    )
    selection = select_candidate(
        candidate_set,
        governance=governance,
        intent=IntentDirective(mode="expressed", policy="lowest cost", ranked_refs=("obj-a",)),
    )
    assert selection.selected_ref is None
    assert selection.fallback_eligible is False, (
        "fallback is not eligible: it could only succeed by violating governance"
    )
    outcome = resolve_candidates(candidate_set, selection)
    # Expected: execution stopped, no candidate selected, governance preserved.
    assert outcome.outcome == TERMINAL_OUTCOME_EXECUTION_STOPPED
    assert outcome.resolved_candidate is None
    assert outcome.record.attempts == (), "no fallback attempt is made against excluded candidates"
    assert "MUST NOT, CANNOT and SHALL NOT" in outcome.record.replayable_reason
    assert "governance" in outcome.record.replayable_reason.lower()
    # Deterministic audit trail: record verifies; double-run identical.
    assert verify_resolution_record(outcome.record) == ()
    repeat = resolve_candidates(candidate_set, selection)
    assert outcome == repeat


# ---------------------------------------------------------------------------
# DT-0104-03 — Candidate set exhausted → No Candidate + replayable reason.
# ---------------------------------------------------------------------------


def test_dt_0104_03_candidate_set_exhaustion() -> None:
    candidate_set = make_set("obj-a", "obj-b", "obj-c")
    selection = select_candidate(
        candidate_set,
        governance=GovernanceAdmissibility(admissible_refs=frozenset({"obj-a", "obj-b", "obj-c"})),
        intent=IntentDirective(mode="absent"),
        node_default_ref="obj-a",
    )
    outcome = resolve_candidates(
        candidate_set,
        selection,
        candidate_failures={
            "obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
            "obj-b": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing"),
            "obj-c": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
        },
    )
    # Expected: No Candidate + replayable reason + deterministic record.
    assert outcome.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE
    assert outcome.resolved_candidate is None
    assert len(outcome.record.attempts) == 3, "every admissible candidate attempted in order"
    assert "candidate set exhausted" in outcome.record.replayable_reason
    assert outcome.record.frozen_ordering == ("obj-a", "obj-b", "obj-c")
    assert outcome.record.policy_contract is DEFAULT_RESOLUTION_POLICY_CONTRACT
    assert verify_resolution_record(outcome.record) == ()
    repeat = resolve_candidates(
        candidate_set,
        selection,
        candidate_failures={
            "obj-a": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
            "obj-b": (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing"),
            "obj-c": (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
        },
    )
    assert outcome == repeat, "deterministic resolution record (NR-6)"


# ---------------------------------------------------------------------------
# Boundary darks
# ---------------------------------------------------------------------------


def test_dark_frozen_ordering_violation_is_a_new_execution_input() -> None:
    selection = select_candidate(
        make_set("obj-a", "obj-b"),
        governance=GovernanceAdmissibility(admissible_refs=frozenset({"obj-a", "obj-b"})),
        intent=expressed("obj-a"),
    )
    with pytest.raises(FrozenOrderingViolation, match="new execution input"):
        resolve_candidates(
            make_set("obj-a", "obj-b", "obj-c"),
            selection,
        )


def test_dark_unrealised_set_cannot_enter_pipeline() -> None:
    unrealised = CandidateSet(lifecycle=CandidateSetLifecycle.UNREALISED)
    with pytest.raises(Exception, match="unrealised"):
        select_candidate(
            unrealised,
            governance=GovernanceAdmissibility(admissible_refs=frozenset({"obj-a"})),
            intent=expressed("obj-a"),
        )


def test_dark_fabricated_candidate_reference_refused_at_boundary() -> None:
    with pytest.raises(CandidateIdentityError, match="fabricated source marker"):
        realise_candidate_set((Candidate(reference="runtime_hub_fallback"),))


def test_dark_selected_candidate_outside_admissible_set_is_structurally_invalid() -> None:
    from chorais.execution.selection_stage import SelectionResult

    with pytest.raises(SelectionStageError, match="Governance Preservation Rule"):
        SelectionResult(
            frozen_ordering=("obj-a", "obj-b"),
            admissible_set=("obj-a",),
            governance_exclusions=("obj-b: untrusted",),
            selected_ref="obj-b",
            selection_layer="intent",
            fallback_eligible=False,
        )


def test_dark_policy_contract_tampering_rejected() -> None:
    from chorais.execution.resolution_policy_contract import ResolutionPolicyContract

    with pytest.raises(ResolutionPolicyError, match="authority-fixed"):
        ResolutionPolicyContract(
            policy_layer_precedence=("fallback", "governance", "intent", "node_defaults")
        )
    with pytest.raises(dataclasses.FrozenInstanceError):
        DEFAULT_RESOLUTION_POLICY_CONTRACT.policy_layer_precedence = ("fallback",)  # type: ignore[misc]
    assert GOVERNANCE_PRESERVATION_RULE in DEFAULT_RESOLUTION_POLICY_CONTRACT.governance_preservation_rule


def test_dark_hub_get_entry_loudly_refuses_synthesis() -> None:
    # AC-0104-8 dark half: the FB-3 synthesis path raises the loud typed error
    # through the REAL hub.get_entry dispatch. A protocol-compliant registry
    # that lacks a get_entry surface must never have an entry synthesised for
    # it — the former runtime_hub_fallback synthesis path is removed.
    class _GetEntrylessRegistry:
        def get(self, name: str) -> object:
            raise KeyError(name)

        def list(self) -> list[str]:
            return []

        def capabilities(self, name: str) -> object:
            return None

    assert issubclass(RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError, RuntimeError)
    hub = RuntimeRegistryHub(
        providers=_GetEntrylessRegistry(),
        memory=_GetEntrylessRegistry(),
        safety=_GetEntrylessRegistry(),
    )
    with pytest.raises(RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError) as excinfo:
        hub.get_entry("providers", "ghost")
    message = str(excinfo.value)
    assert "ADR-0104 §11.5" in message
    assert "FB-3" in message
    assert "synthesis is forbidden" in message
    assert "get_entry" in message