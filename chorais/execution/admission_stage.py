"""ECOS-CORE Stratum 3 — ADR-0104 Admission stage.

Implements Admission as the stage that follows Resolution (ADR-0104 §10,
NR-4), evaluating five admission concerns with short-circuit permitted:

    Reachability → Existence → Resource Availability → Trust → Governance

Authority-boundary posture (§10, §14, NR-8):

- Admission **follows** Resolution: it consumes a :class:`ResolutionOutcome`;
  it never re-resolves, re-selects or re-filters (NR-3/NR-4).
- Admission is **distinct from resolution-time evaluator surfaces** (§21
  surfaces 2–4 consumed by reference): concern results are received as
  evidence; this stage never re-runs or re-owns evaluator pipeline gating.
- The **Trust** concern consumes external trust evidence. This stage performs
  **no trust evaluation** — trust is external (NR-8, §14); trust surfaces
  (ADR-0105) are not authorised for implementation in this stratum.
- Admission performs **no authority act**: it never accepts, rejects,
  promotes, disposes or mutates candidate state. ``NOT_ADMITTED`` is a
  first-class failure-class outcome value (§11), not a governance verdict.

Normative boundaries honoured:

- NR-4  Admission follows Resolution.
- NR-5  ``NOT_ADMITTED`` is a first-class outcome value; short-circuit is
        recorded, never silent.
- NR-6  Admission is deterministic over identical concern evidence.
- NR-7  The admission record carries the resolution record reference and
        concern evidence for replay.
- §15A  Admission is not hub-owned; this module sits outside the RegistryHub
        (ADR-0097).

See CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md for the §21 estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from chorais.execution.resolution_policy_contract import (
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
)
from chorais.execution.resolution_stage import (
    FAILURE_CLASS_NOT_ADMITTED,
    ResolutionOutcome,
    ResolutionStageError,
)

__all__ = [
    "ADMISSION_CONCERN_ORDER",
    "CONCERN_REACHABILITY",
    "CONCERN_EXISTENCE",
    "CONCERN_RESOURCE_AVAILABILITY",
    "CONCERN_TRUST",
    "CONCERN_GOVERNANCE",
    "CONCERN_NOT_EVALUATED",
    "ConcernResult",
    "AdmissionResult",
    "AdmissionStageError",
    "admit_candidate",
]


CONCERN_REACHABILITY = "reachability"
CONCERN_EXISTENCE = "existence"
CONCERN_RESOURCE_AVAILABILITY = "resource_availability"
CONCERN_TRUST = "trust"
CONCERN_GOVERNANCE = "governance"

# §10 canonical concern order; short-circuit permitted in this order only.
ADMISSION_CONCERN_ORDER: tuple[str, ...] = (
    CONCERN_REACHABILITY,
    CONCERN_EXISTENCE,
    CONCERN_RESOURCE_AVAILABILITY,
    CONCERN_TRUST,
    CONCERN_GOVERNANCE,
)

CONCERN_NOT_EVALUATED = "NOT_EVALUATED"


class AdmissionStageError(RuntimeError):
    """Raised when admission semantics are violated (§10, NR-4)."""


@dataclass(frozen=True)
class ConcernResult:
    """One concern's evaluation result, received as evidence (§10, NR-8)."""

    concern: str
    passed: bool
    reason: str = ""

    def __post_init__(self) -> None:
        if self.concern not in ADMISSION_CONCERN_ORDER:
            raise AdmissionStageError(
                f"Unknown admission concern {self.concern!r}; valid concerns "
                f"(canonical order): {list(ADMISSION_CONCERN_ORDER)}."
            )


@dataclass(frozen=True)
class AdmissionResult:
    """The output of Admission (§10): admitted or not admitted, with evidence.

    ``short_circuited_at`` records the concern at which evaluation stopped
    (short-circuit permitted, §10) or ``None`` when all five concerns were
    evaluated. Concerns after the short-circuit carry ``NOT_EVALUATED``.
    """

    admitted: bool
    concern_results: tuple[ConcernResult, ...]
    short_circuited_at: str | None
    failure_class: str | None  # FAILURE_CLASS_NOT_ADMITTED when not admitted
    evidence: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.admitted and self.short_circuited_at is not None:
            raise AdmissionStageError(
                "A short-circuited admission cannot be admitted: short-circuit "
                "occurs on a failed concern (§10)."
            )
        if self.admitted and self.failure_class is not None:
            raise AdmissionStageError("An admitted candidate carries no failure class.")
        if not self.admitted and self.failure_class != FAILURE_CLASS_NOT_ADMITTED:
            raise AdmissionStageError(
                f"A non-admitted outcome carries failure class "
                f"{FAILURE_CLASS_NOT_ADMITTED!r} (§11, first-class outcome "
                f"value); got {self.failure_class!r}."
            )


def admit_candidate(
    resolution: ResolutionOutcome,
    concern_results: Mapping[str, ConcernResult],
) -> AdmissionResult:
    """Admit (or not admit) a resolved candidate (§10, NR-4).

    ``concern_results`` supplies the concern evaluations received as evidence.
    Concerns are evaluated in canonical order; the first failed concern
    short-circuits evaluation (permitted, §10) and the remaining concerns are
    recorded as ``NOT_EVALUATED``. A concern result missing **before** any
    failure is a loud error: the caller must supply results in canonical
    order without gaps.

    Admission performs no authority act: the result is evidence for external
    authority disposition, never an acceptance or rejection.
    """
    if resolution.outcome != TERMINAL_OUTCOME_CANDIDATE_SELECTED:
        raise ResolutionStageError(
            "Admission follows Resolution (NR-4): only a resolved candidate "
            f"(outcome {TERMINAL_OUTCOME_CANDIDATE_SELECTED}) can be admitted; "
            f"got outcome {resolution.outcome!r}. A non-selected resolution is "
            "a first-class terminal outcome — there is nothing to admit."
        )

    results: list[ConcernResult] = []
    evidence: list[str] = [
        f"admission follows resolution of candidate "
        f"{resolution.resolved_candidate!r} (NR-4; record outcome "
        f"{resolution.outcome!r}, replayable reason: "
        f"{resolution.record.replayable_reason!r})"
    ]

    short_circuited_at: str | None = None
    for index, concern in enumerate(ADMISSION_CONCERN_ORDER):
        result = concern_results.get(concern)
        if result is None:
            if short_circuited_at is not None:
                results.append(
                    ConcernResult(concern=concern, passed=False, reason=CONCERN_NOT_EVALUATED)
                )
                continue
            raise AdmissionStageError(
                f"Admission concern {concern!r} (position {index} in canonical "
                "order) has no supplied result and no short-circuit has "
                "occurred: concern results must be supplied in canonical "
                "order without gaps (§10)."
            )
        if result.concern != concern:
            raise AdmissionStageError(
                f"Concern result for position {index} carries concern "
                f"{result.concern!r}; canonical order requires {concern!r}."
            )
        results.append(result)
        evidence.append(
            f"concern {concern!r}: {'PASS' if result.passed else 'FAIL'}"
            + (f" ({result.reason})" if result.reason else "")
        )
        if not result.passed:
            short_circuited_at = concern
            evidence.append(
                f"short-circuit at {concern!r} (permitted, §10); remaining "
                "concerns recorded NOT_EVALUATED"
            )
            for remaining in ADMISSION_CONCERN_ORDER[index + 1 :]:
                results.append(
                    ConcernResult(concern=remaining, passed=False, reason=CONCERN_NOT_EVALUATED)
                )
            break

    admitted = short_circuited_at is None
    if admitted:
        evidence.append(
            "all five concerns passed: candidate admitted for external "
            "authority disposition (admission performs no authority act)"
        )
    return AdmissionResult(
        admitted=admitted,
        concern_results=tuple(results),
        short_circuited_at=short_circuited_at,
        failure_class=None if admitted else FAILURE_CLASS_NOT_ADMITTED,
        evidence=tuple(evidence),
    )