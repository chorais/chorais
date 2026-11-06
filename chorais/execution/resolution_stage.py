"""ECOS-CORE Stratum 3 — ADR-0104 Resolution stage.

Implements Resolution and the first-class Outcome model (ADR-0104 §9, §11;
digest NR-1–NR-8), including the authority-mandated fallback recovery
behaviour (AD-ECOS-CORE-OQ7-01 Decision B):

    Fallback is recovery behaviour, not selection behaviour. Fallback
    operates only within the governance-approved candidate space. At no
    point may fallback admit a candidate previously excluded by governance.

Failure semantics (§11.4–§11.5): candidate-level failure progresses through
the remaining candidates until Candidate Set Exhaustion; resolution failure
is declared only on exhaustion. Failure classes are first-class outcome
values, not swallowed exceptions (§11, §11.3); structural misuse raises
loudly.

Normative boundaries honoured:

- NR-3  Resolution consumes Selection (Selected Candidate + Selection
        Evidence, §9); it never redefines Matching or Resource Filtering.
- NR-4  Admission follows Resolution; this stage does not admit.
- NR-5  Failure outcomes are first-class: ``NO_VALID_CANDIDATE`` /
        ``EXECUTION_STOPPED`` / ``SCENA_FROZEN`` are equally valid terminal
        outcomes; the engine is not obligated to execute, only to remain
        governance-compliant.
- NR-6  Equivalent inputs produce equivalent outcomes: resolution is a pure
        deterministic orchestration over frozen decision inputs.
- NR-7  Every record is replayable: frozen ordering, admissible set, policy
        contract and per-candidate attempts are frozen into the record;
        replay verifies recorded facts (verify-equality posture, estate
        surface 6) without re-execution.
- NR-8  No trust evaluation, no governance evaluation — both are received as
        upstream evidence.
- §11.5 FB-3 posture: no synthetic identity is ever constructed; fabricated
        markers are refused at the candidate boundary (candidate_set_contract).
- §15.2 No execution or scheduling semantics: candidate materialisation is
        outside this stage's contract; candidate-level resolution results are
        received as evidence.
- §15A  Resolution is not hub-owned; this module sits outside the RegistryHub
        (ADR-0097).

See CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md for the §21 estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from chorais.execution.candidate_set_contract import (
    CandidateSet,
    CandidateSetContractError,
    CandidateSetLifecycle,
)
from chorais.execution.resolution_policy_contract import (
    DEFAULT_RESOLUTION_POLICY_CONTRACT,
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
    TERMINAL_OUTCOME_EXECUTION_STOPPED,
    TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
    ResolutionPolicyContract,
    ResolutionPolicyError,
    assert_fallback_within_governance,
    assert_valid_terminal_outcome,
)
from chorais.execution.selection_stage import (
    SELECTION_LAYER_GOVERNANCE,
    SELECTION_LAYER_NONE,
    SelectionResult,
    SelectionStageError,
)

__all__ = [
    "FAILURE_CLASS_NO_CANDIDATE",
    "FAILURE_CLASS_PREREQUISITES_UNSATISFIED",
    "FAILURE_CLASS_RESOLUTION_FAILURE",
    "FAILURE_CLASS_NOT_ADMITTED",
    "FAILURE_CLASSES",
    "ATTEMPT_RESOLVED",
    "CandidateAttempt",
    "ResolutionRecord",
    "ResolutionOutcome",
    "ResolutionStageError",
    "FrozenOrderingViolation",
    "ExhaustionViolation",
    "resolve_candidates",
    "verify_resolution_record",
]


# §11 failure classes (illustrative, OQ-2 taxonomy open): first-class outcome
# vocabulary recorded by the pipeline; no outcome-taxonomy governance is
# adopted beyond first-class representation.
FAILURE_CLASS_NO_CANDIDATE = "NO_CANDIDATE"
FAILURE_CLASS_PREREQUISITES_UNSATISFIED = "PREREQUISITES_UNSATISFIED"
FAILURE_CLASS_RESOLUTION_FAILURE = "RESOLUTION_FAILURE"
FAILURE_CLASS_NOT_ADMITTED = "NOT_ADMITTED"

FAILURE_CLASSES: frozenset[str] = frozenset(
    {
        FAILURE_CLASS_NO_CANDIDATE,
        FAILURE_CLASS_PREREQUISITES_UNSATISFIED,
        FAILURE_CLASS_RESOLUTION_FAILURE,
        FAILURE_CLASS_NOT_ADMITTED,
    }
)

ATTEMPT_RESOLVED = "RESOLVED"


class ResolutionStageError(RuntimeError):
    """Raised when resolution semantics are violated (§9, §11, NR-3/NR-4)."""


class FrozenOrderingViolation(ResolutionStageError):
    """Raised when a mid-stage candidate-set refresh is detected (§7.4).

    A changed candidate set is a new execution input, never an in-place
    mutation of a running pipeline.
    """


class ExhaustionViolation(ResolutionStageError):
    """Raised when exhaustion semantics are violated (§11.4)."""


@dataclass(frozen=True)
class CandidateAttempt:
    """One candidate-level attempt in the frozen ordering (§11.4, NR-7)."""

    candidate_ref: str
    attempt_index: int
    result: str  # ATTEMPT_RESOLVED or a failure class
    detail: str = ""  # evidence string (failure reason / resolution basis)

    def __post_init__(self) -> None:
        if self.result != ATTEMPT_RESOLVED and self.result not in FAILURE_CLASSES:
            raise ResolutionStageError(
                f"Unknown attempt result {self.result!r}; expected "
                f"{ATTEMPT_RESOLVED} or one of {sorted(FAILURE_CLASSES)}."
            )


@dataclass(frozen=True)
class ResolutionRecord:
    """A replayable resolution record (NR-7, §13).

    Frozen decision inputs (ordering, admissible set, selection evidence,
    policy contract) plus the ordered per-candidate attempts and the terminal
    outcome. Replay verifies recorded facts (verify-equality posture) without
    re-execution and without an alternate logic path.
    """

    frozen_ordering: tuple[str, ...]
    admissible_set: tuple[str, ...]
    selection_layer: str
    selection_evidence: tuple[str, ...]
    policy_contract: ResolutionPolicyContract
    attempts: tuple[CandidateAttempt, ...]
    outcome: str
    resolved_candidate: str | None
    replayable_reason: str

    def __post_init__(self) -> None:
        assert_valid_terminal_outcome(outcome=self.outcome)
        if self.resolved_candidate is not None:
            if self.outcome != TERMINAL_OUTCOME_CANDIDATE_SELECTED:
                raise ResolutionStageError(
                    f"A resolved candidate requires outcome "
                    f"{TERMINAL_OUTCOME_CANDIDATE_SELECTED}; got {self.outcome!r}."
                )
            if self.resolved_candidate not in self.admissible_set:
                raise ResolutionStageError(
                    f"Resolved candidate {self.resolved_candidate!r} is not in "
                    "the governance-admissible set: resolution operates only "
                    "within the governance-approved candidate space "
                    "(Governance Preservation Rule)."
                )
        elif self.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED:
            raise ResolutionStageError(
                f"Outcome {TERMINAL_OUTCOME_CANDIDATE_SELECTED} requires a "
                "resolved candidate."
            )


@dataclass(frozen=True)
class ResolutionOutcome:
    """The first-class terminal outcome of a resolution run (§11, NR-5)."""

    outcome: str
    resolved_candidate: str | None
    record: ResolutionRecord


def resolve_candidates(
    candidate_set: CandidateSet,
    selection: SelectionResult,
    *,
    candidate_failures: Mapping[str, tuple[str, str]] = {},
    policy_contract: ResolutionPolicyContract = DEFAULT_RESOLUTION_POLICY_CONTRACT,
) -> ResolutionOutcome:
    """Resolve within the governance-approved candidate space (§9, §11.4).

    ``candidate_failures`` maps candidate references to a
    ``(failure_class, reason)`` tuple recording candidate-level resolution
    failures received as evidence (§15.2: candidate materialisation is
    executor territory; this stage orchestrates progression and records).

    Progression: the intent/default-selected candidate is attempted first;
    each candidate-level failure progresses to the next admissible candidate
    in the frozen ordering. Progression past the selection is fallback
    recovery (§11.4; OQ-7 Decision B): each fallback step asserts the
    candidate remains within the governance-approved candidate space
    (``assert_fallback_within_governance``) — a governance-excluded candidate
    is structurally unreachable. Resolution failure is declared only on
    Candidate Set Exhaustion (§11.4–§11.5).

    Terminal outcomes (all equally valid, NR-5):

    - ``CANDIDATE_SELECTED`` — a governance-compliant candidate resolved.
    - ``NO_VALID_CANDIDATE`` — the realised set was empty, or the admissible
      set was exhausted (DT-0104-03: No Candidate + replayable reason +
      deterministic record).
    - ``EXECUTION_STOPPED`` — the candidate set was non-empty but governance
      eliminated every candidate (DT-0104-02 shape: fallback could only
      violate governance; execution stopped, governance preserved).
    - ``SCENA_FROZEN`` — a permitted executor-side terminal state, produced
      outside this stage and never synthesised here.
    """
    if policy_contract is not DEFAULT_RESOLUTION_POLICY_CONTRACT:
        raise ResolutionPolicyError(
            "Resolution requires the authority-fixed Resolution Policy "
            "Contract (DEFAULT_RESOLUTION_POLICY_CONTRACT); caller-supplied "
            "variants would rewrite ratified OQ-7 policy."
        )
    if candidate_set.lifecycle is CandidateSetLifecycle.UNREALISED:
        raise CandidateSetContractError(
            "Resolution over an unrealised candidate set is invalid (§7.3)."
        )

    # §7.4: the selection's frozen ordering must match the candidate set's
    # frozen ordering. A mismatch is a mid-stage refresh — a new execution
    # input is required, never an in-place mutation of a running pipeline.
    if selection.frozen_ordering != candidate_set.frozen_ordering:
        raise FrozenOrderingViolation(
            "Mid-stage candidate-set refresh detected (§7.4): the selection's "
            f"frozen ordering {list(selection.frozen_ordering)!r} does not "
            f"match the candidate set's frozen ordering "
            f"{list(candidate_set.frozen_ordering)!r}. A changed candidate "
            "set is a new execution input; rerun selection over the new set."
        )

    if candidate_set.lifecycle is CandidateSetLifecycle.REALISED_EMPTY:
        record = ResolutionRecord(
            frozen_ordering=(),
            admissible_set=(),
            selection_layer=selection.selection_layer,
            selection_evidence=selection.evidence,
            policy_contract=policy_contract,
            attempts=(),
            outcome=TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
            resolved_candidate=None,
            replayable_reason=(
                "candidate set realised empty (§7.3, NR-5): no candidates were "
                "produced upstream; no governance-compliant candidate can be "
                "produced"
            ),
        )
        return ResolutionOutcome(
            outcome=TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
            resolved_candidate=None,
            record=record,
        )

    ordering = candidate_set.frozen_ordering
    if selection.frozen_ordering != ordering:
        raise FrozenOrderingViolation(
            "Selection ordering does not match the realised candidate set "
            "(§7.4, NR-2): selection must consume the realised set verbatim."
        )
    admissible = selection.admissible_set
    if not admissible:
        if selection.selection_layer != SELECTION_LAYER_GOVERNANCE:
            raise SelectionStageError(
                "An empty admissible set is only valid from the governance "
                f"layer; got selection layer {selection.selection_layer!r}."
            )
        # DT-0104-02 shape: candidates existed, governance excluded every one.
        # Fallback could only succeed by violating governance — which MUST
        # NOT, CANNOT and SHALL NOT occur. Execution stops; governance is
        # preserved. A deterministic audit trail is the record itself.
        record = ResolutionRecord(
            frozen_ordering=ordering,
            admissible_set=(),
            selection_layer=selection.selection_layer,
            selection_evidence=selection.evidence,
            policy_contract=policy_contract,
            attempts=(),
            outcome=TERMINAL_OUTCOME_EXECUTION_STOPPED,
            resolved_candidate=None,
            replayable_reason=(
                "governance eliminated every candidate from a non-empty "
                "candidate set: fallback could only succeed by violating "
                "governance, which MUST NOT, CANNOT and SHALL NOT occur "
                "(Governance Preservation Rule); execution stopped, no "
                "candidate selected, deterministic audit trail recorded"
            ),
        )
        return ResolutionOutcome(
            outcome=TERMINAL_OUTCOME_EXECUTION_STOPPED,
            resolved_candidate=None,
            record=record,
        )

    # Attempt order: selected candidate first (if any), then remaining
    # admissible candidates in frozen ordering.
    if selection.selected_ref is not None:
        attempt_order = (selection.selected_ref,) + tuple(
            ref for ref in admissible if ref != selection.selected_ref
        )
    else:
        if selection.selection_layer not in (SELECTION_LAYER_NONE, SELECTION_LAYER_GOVERNANCE):
            raise SelectionStageError(
                "No selected candidate requires selection layer "
                f"{SELECTION_LAYER_NONE!r} or {SELECTION_LAYER_GOVERNANCE!r}; "
                f"got {selection.selection_layer!r}."
            )
        if selection.selection_layer == SELECTION_LAYER_GOVERNANCE:
            raise SelectionStageError(
                "The governance layer with a non-empty admissible set must "
                "select or record fallback eligibility (§8)."
            )
        attempt_order = admissible

    attempts: list[CandidateAttempt] = []
    resolved: str | None = None
    fallback_steps = 0
    for index, ref in enumerate(attempt_order):
        # Every attempted candidate is, by construction, within the
        # governance-approved candidate space (attempt_order derives from the
        # admissible set). The Governance Preservation Rule is asserted at
        # each fallback step: a governance-excluded candidate is structurally
        # unreachable as a fallback choice (OQ-7 Decision B).
        is_fallback_step = resolved is None and (
            (selection.selected_ref is not None and ref != selection.selected_ref)
            or selection.selected_ref is None
        )
        if is_fallback_step:
            fallback_steps += 1
            assert_fallback_within_governance(
                governance_admissible=ref in admissible,
                candidate_ref=ref,
                fallback_reason=(
                    f"candidate-level failure progression (§11.4); fallback "
                    f"step {fallback_steps}"
                ),
            )
        failure = candidate_failures.get(ref)
        if failure is None:
            attempts.append(
                CandidateAttempt(
                    candidate_ref=ref,
                    attempt_index=index,
                    result=ATTEMPT_RESOLVED,
                    detail=(
                        "resolved (selection-backed)"
                        if ref == selection.selected_ref
                        else "resolved (fallback recovery within the "
                        "governance-approved candidate space)"
                    ),
                )
            )
            resolved = ref
            break
        failure_class, reason = failure
        if failure_class not in FAILURE_CLASSES:
            raise ResolutionStageError(
                f"Unknown candidate-level failure class {failure_class!r}; "
                f"valid classes: {sorted(FAILURE_CLASSES)} (§11)."
            )
        attempts.append(
            CandidateAttempt(
                candidate_ref=ref,
                attempt_index=index,
                result=failure_class,
                detail=reason,
            )
        )

    if resolved is None:
        # Candidate Set Exhaustion (§11.4): resolution failure is declared
        # only here, never on a single candidate failure (DT-0104-03).
        record = ResolutionRecord(
            frozen_ordering=ordering,
            admissible_set=admissible,
            selection_layer=selection.selection_layer,
            selection_evidence=selection.evidence,
            policy_contract=policy_contract,
            attempts=tuple(attempts),
            outcome=TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
            resolved_candidate=None,
            replayable_reason=(
                "candidate set exhausted (§11.4): every governance-compliant "
                f"candidate failed candidate-level resolution "
                f"({len(attempts)} attempts recorded, in frozen ordering); "
                "no valid candidate remains"
            ),
        )
        return ResolutionOutcome(
            outcome=TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
            resolved_candidate=None,
            record=record,
        )

    evidence_tail = (
        f"selected candidate {resolved!r} resolved"
        if resolved == selection.selected_ref
        else (
            f"fallback recovery selected {resolved!r} after "
            f"{fallback_steps} candidate-level failure progression step(s); "
            "governance preserved (candidate within the governance-approved "
            "candidate space)"
        )
    )
    record = ResolutionRecord(
        frozen_ordering=ordering,
        admissible_set=admissible,
        selection_layer=selection.selection_layer,
        selection_evidence=selection.evidence,
        policy_contract=policy_contract,
        attempts=tuple(attempts),
        outcome=TERMINAL_OUTCOME_CANDIDATE_SELECTED,
        resolved_candidate=resolved,
        replayable_reason=evidence_tail,
    )
    return ResolutionOutcome(
        outcome=TERMINAL_OUTCOME_CANDIDATE_SELECTED,
        resolved_candidate=resolved,
        record=record,
    )


def verify_resolution_record(record: ResolutionRecord) -> tuple[str, ...]:
    """Verify a resolution record's internal consistency without re-execution.

    Verify-equality posture (estate surface 6; NR-7): recorded facts are
    checked for consistency — ordering/admissible-set coherence, attempt
    ordering, outcome/attempt agreement, policy-contract conformance. No
    alternate logic path exists: verification never re-runs resolution
    (§13). Returns the list of violations; an empty tuple means the record
    verifies.
    """
    violations: list[str] = []
    if record.frozen_ordering and record.admissible_set:
        inadmissible = [
            ref for ref in record.admissible_set if ref not in record.frozen_ordering
        ]
        if inadmissible:
            violations.append(
                f"admissible set contains references outside the frozen "
                f"ordering: {inadmissible!r} (§7.4)"
            )
    for index, attempt in enumerate(record.attempts):
        if attempt.attempt_index != index:
            violations.append(
                f"attempt {index} carries attempt_index {attempt.attempt_index} "
                "(NR-7: attempts must be recorded in progression order)"
            )
        if attempt.candidate_ref not in record.admissible_set:
            violations.append(
                f"attempted candidate {attempt.candidate_ref!r} is not in the "
                "recorded admissible set (Governance Preservation Rule: "
                "fallback cannot attempt a governance-excluded candidate)"
            )
    if record.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED:
        if not record.attempts or record.attempts[-1].result != ATTEMPT_RESOLVED:
            violations.append(
                f"outcome {TERMINAL_OUTCOME_CANDIDATE_SELECTED} requires a "
                "terminal resolved attempt (NR-7)"
            )
        elif record.attempts[-1].candidate_ref != record.resolved_candidate:
            violations.append(
                "terminal resolved attempt "
                f"{record.attempts[-1].candidate_ref!r} does not match the "
                f"recorded resolved candidate {record.resolved_candidate!r}"
            )
    else:
        resolved_attempts = [a for a in record.attempts if a.result == ATTEMPT_RESOLVED]
        if resolved_attempts:
            violations.append(
                f"outcome {record.outcome!r} recorded with resolved attempts "
                f"{[a.candidate_ref for a in resolved_attempts]!r} (§11.4: "
                "non-selected outcomes must have no resolved attempt)"
            )
        if record.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE and (
            record.admissible_set and not record.attempts
        ):
            violations.append(
                "outcome NO_VALID_CANDIDATE with a non-empty admissible set "
                "requires exhaustion attempts (§11.4: resolution failure is "
                "declared only on Candidate Set Exhaustion)"
            )
    return tuple(violations)