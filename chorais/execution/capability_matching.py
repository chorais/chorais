"""ECOS-CORE Stratum 2 — ADR-0102 Capability Matching engine.

Implements the matching stage of the ratified capability architecture
(ADR-0102 §11, NR-6): given a stated Capability requirement, produce candidate
possibilities — and nothing more.

Boundary (binding, ADR-0102):

- NR-6  "Capability Matching SHALL produce candidate possibilities. Capability
        Matching SHALL NOT perform Selection. SHALL NOT perform Resolution.
        SHALL NOT perform Admission."
- §11.2 the formal separation of ``Requirement→Matching→Candidate Production``
        from ``Selection→Resolution→Admission→Execution`` (ADR-0104).
- §11.4 Trait filtering participates in the matching stage as property-test
        narrowing "without scoring or ranking"; query and operator syntax for
        trait filters remains owned by ADR-0106 (BC-4) — the filter model here
        is an in-process property-test carrier, not a query language.
- §12   Matching is expected to become a primary producer of Candidate Sets;
        Candidate Set governance belongs to ADR-0104. This module adopts **no
        outcome taxonomy** for matching failure modes (§12) — failure reasons
        are descriptive strings recorded for evidence, not architectural
        outcomes.
- BC-1  No resource machinery; BC-3 no trust scoring; BC-4 no query syntax.
- §14A/RA-5/RA-6/RA-7  No identity is minted or resolved during matching;
        matching output never becomes trust input; capability is not plugin
        identity.
- NR-2  Traits narrow candidates but never satisfy capability requirements in
        isolation.

Registry objects are consumed as mappings carrying (at minimum) a registry
object identity, ADR-0101 plugin-origin metadata, and hydrated capability
metadata produced by ``capability_contract.hydrate_capability_declarations``.
The engine is pure: it mutates nothing, executes nothing, and returns
possibilities in input order.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

from .capability_contract import (
    CAPABILITY_METADATA_KEY,
    CapabilityDeclarationError,
    CapabilityVocabularyError,
    validate_capability_name,
)

__all__ = [
    "MATCHING_STAGE_TERMINUS",
    "CapabilityRequirement",
    "TraitFilter",
    "CandidatePossibility",
    "MatchingResult",
    "CapabilityMatchingEngine",
    "CapabilityMatchingBoundaryError",
    "satisfaction_from_possibilities",
]


# §11.3: recorded pipeline terminus. Matching terminates at candidate
# production; Selection/Resolution/Admission/Execution belong to ADR-0104.
# This constant is evidence for the pipeline-separation acceptance criterion
# (AC-0102-10) and carries no execution semantics.
MATCHING_STAGE_TERMINUS = "candidate-production"


class CapabilityMatchingBoundaryError(RuntimeError):
    """Raised when matching output would leak beyond the candidate-possibility
    boundary (NR-6, §11.2–11.3, BC-2)."""


@dataclass(frozen=True)
class TraitFilter:
    """A trait property-test filter participating in the matching stage
    (§11.4). Narrowing only: no scoring, no ranking, no ordering authority.

    ``property_tests`` maps trait property names to expected values; a
    candidate's trait properties must contain every expected key/value to
    survive narrowing. Complex operators/query syntax remain ADR-0106 (BC-4).
    """

    property_tests: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.property_tests, Mapping):
            raise CapabilityDeclarationError("trait filter property tests must be a mapping")


@dataclass(frozen=True)
class CapabilityRequirement:
    """A stated capability requirement (§11.1, §10.1).

    Requires a capability (vocabulary-validated, never an implementation
    reference) and optionally narrows candidates through trait filters and/or
    required trait names. Traits narrow; they never substitute for the
    capability requirement itself (NR-2).
    """

    capability: str
    required_traits: tuple[str, ...] = ()
    trait_filters: tuple[TraitFilter, ...] = ()

    def __post_init__(self) -> None:
        validate_capability_name(self.capability)


@dataclass(frozen=True)
class CandidatePossibility:
    """A candidate possibility produced by matching (§11.1, §5.1 ADR-0104
    anticipates Candidates; ADR-0102 produces the *possibilities* stage).

    Carries the registry object reference verbatim (no identity minting,
    §14A) and the descriptive basis on which the object was found to provide
    the required capability. Possibilities are unordered relative to input
    order (order preservation is a boundary guarantee, not a ranking).
    """

    registry_object_identity: str
    provided_capability: str
    plugin_origin: str = ""
    traits: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.registry_object_identity, str) or not self.registry_object_identity:
            raise CapabilityMatchingBoundaryError(
                "candidate possibility requires a registry object identity reference"
            )
        if not self.provided_capability:
            raise CapabilityMatchingBoundaryError(
                "candidate possibility requires the provided capability it was produced from"
            )


@dataclass(frozen=True)
class MatchingResult:
    """The complete output of a matching operation: candidate possibilities
    and descriptive exclusion reasons (§12 — no outcome taxonomy adopted;
    reasons are evidence strings, not architectural outcomes)."""

    requirement_capability: str
    candidate_possibilities: tuple[CandidatePossibility, ...]
    exclusions: tuple[str, ...] = ()
    stage_terminus: str = MATCHING_STAGE_TERMINUS

    def __post_init__(self) -> None:
        if self.stage_terminus != MATCHING_STAGE_TERMINUS:
            raise CapabilityMatchingBoundaryError(
                "matching results terminate at candidate production (NR-6, §11.3); "
                f"unknown terminus {self.stage_terminus!r}"
            )


def _capability_entries(entry: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    capabilities = entry.get(CAPABILITY_METADATA_KEY) or ()
    return [c for c in capabilities if isinstance(c, Mapping)]


def _trait_names_of(entry: Mapping[str, Any]) -> tuple[str, ...]:
    names: list[str] = []
    for capability_entry in _capability_entries(entry):
        for trait in capability_entry.get("declared_traits") or ():
            if isinstance(trait, Mapping):
                name = trait.get("name")
                if isinstance(name, str):
                    names.append(name)
    return tuple(names)


def _trait_properties_of(entry: Mapping[str, Any]) -> dict[str, Any]:
    properties: dict[str, Any] = {}
    for capability_entry in _capability_entries(entry):
        for trait in capability_entry.get("declared_traits") or ():
            if isinstance(trait, Mapping):
                props = trait.get("properties")
                if isinstance(props, Mapping):
                    properties.update(props)
    return properties


class CapabilityMatchingEngine:
    """Deterministic Capability Matching (§11.1–11.3, NR-6).

    ``match`` consumes a requirement and a sequence of registry-object
    metadata mappings and returns a :class:`MatchingResult`. The engine:

    - includes a registry object as a candidate possibility exactly when its
      hydrated capability metadata provides the required capability (§10.3:
      a dependency is satisfied when one or more candidates provide the
      required capability — any one of multiple implementations, NR-5);
    - applies trait filters as property-test narrowing after capability match
      (§11.4: ``Capability Match → Trait Filter → Candidate Production``);
    - preserves input order, emits no scores, performs no selection,
      resolution, admission, ordering authority, or execution (NR-6, BC-2).

    Objects lacking hydrated capability metadata cannot provide capabilities
    and are excluded with a recorded reason (NR-4 chain: capabilities reach
    registry objects only through the declaration→hydration path).
    """

    def match(
        self,
        requirement: CapabilityRequirement,
        registry_objects: Sequence[Mapping[str, Any]],
    ) -> MatchingResult:
        validate_capability_name(requirement.capability)
        possibilities: list[CandidatePossibility] = []
        exclusions: list[str] = []
        for index, entry in enumerate(registry_objects):
            if not isinstance(entry, Mapping):
                raise CapabilityDeclarationError(
                    f"registry object at position {index} is not a metadata mapping"
                )
            identity = entry.get("registry_object_identity") or entry.get("identity")
            if not isinstance(identity, str) or not identity:
                exclusions.append(
                    f"position {index}: registry object carries no identity reference"
                )
                continue
            capabilities = entry.get(CAPABILITY_METADATA_KEY) or ()
            providers: list[Mapping[str, Any]] = []
            for capability_entry in capabilities:
                if isinstance(capability_entry, Mapping) and (
                    capability_entry.get("capability") == requirement.capability
                ):
                    providers.append(capability_entry)
            if not providers:
                if capabilities:
                    provided = sorted(
                        str(c.get("capability"))
                        for c in capabilities
                        if isinstance(c, Mapping) and c.get("capability")
                    )
                    exclusions.append(
                        f"{identity}: provides {provided}, does not provide "
                        f"{requirement.capability!r}"
                    )
                else:
                    exclusions.append(
                        f"{identity}: carries no hydrated capability metadata "
                        "(capabilities reach registry objects only via the "
                        "declaration→hydration path, §8/§13)"
                    )
                continue
            provider = providers[0]
            trait_names = _trait_names_of(entry)
            missing_required = [
                trait for trait in requirement.required_traits if trait not in trait_names
            ]
            if missing_required:
                exclusions.append(
                    f"{identity}: missing required trait(s) {missing_required} (NR-2: "
                    "traits narrow; they do not substitute for the capability match)"
                )
                continue
            properties = _trait_properties_of(entry)
            failed_tests = [
                prop
                for prop_filter in requirement.trait_filters
                for prop, expected in prop_filter.property_tests.items()
                if prop not in properties or properties[prop] != expected
            ]
            if failed_tests:
                exclusions.append(
                    f"{identity}: trait property test(s) failed for {sorted(set(failed_tests))} "
                    "(§11.4 narrowing)"
                )
                continue
            possibilities.append(
                CandidatePossibility(
                    registry_object_identity=identity,
                    provided_capability=requirement.capability,
                    plugin_origin=str(provider.get("source") or ""),
                    traits=trait_names,
                )
            )
        return MatchingResult(
            requirement_capability=requirement.capability,
            candidate_possibilities=tuple(possibilities),
            exclusions=tuple(exclusions),
        )

    def assert_stage_boundary(self) -> None:
        """Structural boundary assertion (§11.3): the engine's stage terminates
        at candidate production and carries no downstream-stage behaviour."""
        if MATCHING_STAGE_TERMINUS != "candidate-production":
            raise CapabilityMatchingBoundaryError(
                "matching stage boundary violated: terminus is not candidate production"
            )
        engine_api = [name for name in dir(self) if not name.startswith("_")]
        forbidden = (
            "select",
            "resolve",
            "admit",
            "execute",
            "schedule",
            "score",
            "rank",
        )
        leaked = [name for name in forbidden if name in engine_api]
        if leaked:
            raise CapabilityMatchingBoundaryError(
                f"matching engine exposes downstream-stage behaviour {leaked} (NR-6, BC-2)"
            )


def satisfaction_from_possibilities(
    requirement: CapabilityRequirement,
    possibilities: Sequence[CandidatePossibility],
) -> bool:
    """Record §10.3 satisfaction semantics as a pure predicate over matching
    output: a dependency is satisfied when one or more candidate possibilities
    provide the required capability. This predicate does not select a provider
    (NR-6) and does not consult traits (NR-2: traits never constitute
    fulfilment in isolation)."""
    del requirement
    return len(possibilities) > 0