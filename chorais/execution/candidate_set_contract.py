"""ECOS-CORE Stratum 3 — ADR-0104 Candidate Set contract.

Implements the Candidate Set as an explicit architectural concept (ADR-0104
§7.3–§7.4, NR-1) for the resolution / selection / admission pipeline:

- Candidate Set lifecycle (§7.3): ``Unrealised → Realised-Empty → Realised``.
  Realisation is the only transition; no other state is admitted.
- Frozen-at-Selection ordering (§7.4): the realised ordering is frozen and
  carried as a replay input. A changed candidate set is a new execution
  input, never a mid-stage refresh.
- Candidate identity validation (ADR-0100 A5): candidate references are
  carried verbatim from upstream producers; no generic identity resolution
  is performed here, and fabricated source markers are refused loudly
  (§11.5 / ADR-0101 §13.4 — detection machinery consumed from
  ``plugin_admission``, retained unchanged).

Normative boundaries honoured:

- NR-1  Candidate Sets are architectural concepts, not implementation details:
        the lifecycle, ordering and realisation operation are first-class.
- NR-2  Selection consumes candidate sets; this module never selects,
        resolves or admits. Candidate production remains with Matching
        (ADR-0102 ``MatchingResult.candidate_possibilities``) and Resource
        Filtering (ADR-0103 ``FilterResult.remaining_possibilities``).
- NR-5  Realised-Empty is a first-class state, not an error.
- NR-6  Realisation is deterministic: ordering is preserved verbatim from the
        upstream producer (order preservation is a boundary guarantee, not a
        ranking).
- NR-8  No trust evaluation; no governance evaluation. Admissibility is
        received as evidence by later stages.

This module sits outside the RegistryHub (ADR-0097, §15A). See
CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md for the §21 estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Sequence

from chorais.execution.plugin_admission import (
    FABRICATED_SOURCE_MARKERS,
    is_fabricated_source,
)

__all__ = [
    "CANDIDATE_SET_FROZEN_ORDERING_NOTE",
    "CandidateSetLifecycle",
    "CandidateSetContractError",
    "CandidateRealisationError",
    "CandidateIdentityError",
    "Candidate",
    "CandidateSet",
    "realise_candidate_set",
    "validate_candidate_reference",
    "assert_candidate_reference_not_fabricated",
]


# §7.4: the ordering frozen at realisation is a replay input; a changed
# candidate set is a new execution input, never a mid-stage refresh.
CANDIDATE_SET_FROZEN_ORDERING_NOTE = (
    "The candidate-set ordering is frozen at realisation and carried as a "
    "replay input (ADR-0104 §7.4). A changed candidate set is a new execution "
    "input; mid-stage refresh is not a valid operation."
)


class CandidateSetLifecycle(str, Enum):
    """The ratified Candidate Set lifecycle (§7.3). Exactly three states."""

    UNREALISED = "UNREALISED"
    REALISED_EMPTY = "REALISED_EMPTY"
    REALISED = "REALISED"


class CandidateSetContractError(RuntimeError):
    """Raised when candidate-set semantics are violated (§7.3–§7.4, NR-1)."""


class CandidateRealisationError(CandidateSetContractError):
    """Raised when realisation is attempted outside its authority (§7.3)."""


class CandidateIdentityError(CandidateSetContractError):
    """Raised when a candidate reference is invalid (ADR-0100 A5, NR-8)."""


@dataclass(frozen=True)
class Candidate:
    """A single realised candidate (§7.3).

    ``reference`` is the registry-object reference carried verbatim from the
    upstream producer — no identity minting, no resolution (ADR-0100 A5,
    §14A). ``basis`` is the descriptive evidence string from the producer
    (e.g. ADR-0102 provided-capability basis); ``origin`` carries plugin
    origin where the upstream possibility carried it.
    """

    reference: str
    basis: str = ""
    origin: str = ""
    traits: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        validate_candidate_reference(self.reference)


@dataclass(frozen=True)
class CandidateSet:
    """A Candidate Set with an explicit lifecycle and frozen ordering (§7.3–§7.4)."""

    lifecycle: CandidateSetLifecycle
    candidates: tuple[Candidate, ...] = ()
    frozen_ordering: tuple[str, ...] = ()
    producer_evidence: tuple[str, ...] = field(default=())

    def __post_init__(self) -> None:
        if self.lifecycle is CandidateSetLifecycle.UNREALISED:
            if self.candidates or self.frozen_ordering:
                raise CandidateSetContractError(
                    "An unrealised candidate set carries no candidates and no "
                    "ordering (§7.3); only the lifecycle state UNREALISED is "
                    "recorded."
                )
            return
        if self.lifecycle is CandidateSetLifecycle.REALISED_EMPTY:
            if self.candidates or self.frozen_ordering:
                raise CandidateSetContractError(
                    "A realised-empty candidate set carries no candidates and "
                    "no ordering (§7.3, NR-5): emptiness is a first-class "
                    "state, not an error."
                )
            return
        if not self.candidates:
            raise CandidateSetContractError(
                "A REALISED candidate set with no candidates is invalid; use "
                "REALISED_EMPTY (§7.3)."
            )
        if self.frozen_ordering != tuple(candidate.reference for candidate in self.candidates):
            raise CandidateSetContractError(
                "Frozen ordering must equal the realised candidate sequence "
                "verbatim (§7.4, NR-6): ordering is a boundary guarantee "
                "carried from the upstream producer, not a ranking."
            )


def validate_candidate_reference(reference: str) -> str:
    """Validate a candidate reference shape (ADR-0100 A5, verbatim carriage).

    A5: no generic identity resolution. The reference is validated for
    carriage only — non-empty, unstipped-of-content, and not a fabricated
    source marker. Semantic resolution of the reference is downstream work
    performed by the estate's identity machinery, not here.
    """
    if not isinstance(reference, str) or not reference or reference.strip() == "":
        raise CandidateIdentityError(
            "Candidate references must be non-empty strings carried verbatim "
            "from the upstream producer (ADR-0100 A5); got "
            f"{reference!r}."
        )
    assert_candidate_reference_not_fabricated(reference)
    return reference


def assert_candidate_reference_not_fabricated(reference: str) -> None:
    """Refuse fabricated source markers loudly (§11.5, ADR-0101 §13.4).

    Detection machinery is consumed from ``plugin_admission`` (retained,
    unchanged): a candidate reference that carries a fabricated marker can
    never enter the pipeline.
    """
    if is_fabricated_source(reference):
        raise CandidateIdentityError(
            f"Candidate reference {reference!r} carries a fabricated source "
            f"marker (known markers: {FABRICATED_SOURCE_MARKERS}). Fabricated "
            "identities must remain explicitly distinguishable from resolved "
            "identities and never enter the resolution pipeline "
            "(ADR-0104 §11.5, ADR-0101 §13.4)."
        )


def realise_candidate_set(
    possibilities: Sequence[Candidate],
    *,
    producer_evidence: Sequence[str] = (),
) -> CandidateSet:
    """Realise a candidate set from upstream producer output (§7.3, NR-2).

    Accepts candidates already derived verbatim from the upstream producers —
    ADR-0102 ``MatchingResult.candidate_possibilities`` and ADR-0103
    ``FilterResult.remaining_possibilities``. Realisation is the only
    Unrealised → Realised transition; the ordering is frozen verbatim (§7.4,
    NR-6). An empty possibility sequence realises ``REALISED_EMPTY`` (NR-5).
    """
    candidates = tuple(possibilities)
    if not candidates:
        return CandidateSet(
            lifecycle=CandidateSetLifecycle.REALISED_EMPTY,
            producer_evidence=tuple(producer_evidence),
        )
    return CandidateSet(
        lifecycle=CandidateSetLifecycle.REALISED,
        candidates=candidates,
        frozen_ordering=tuple(candidate.reference for candidate in candidates),
        producer_evidence=tuple(producer_evidence),
    )