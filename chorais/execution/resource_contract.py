"""ECOS-CORE Stratum 2 — ADR-0103 Resource Architecture contract.

Implements the ratified Resource dimension (ADR-0103): Resource as an
observed environmental attribute — observation-based, measurable (NR-3),
potentially changing — with observation records, state vocabulary, freshness,
federation surfaces, and the Resource Filtering stage.

Normative sources (ADR-0103):

- §5.1/§4/NR-2  A Resource originates from observation, never assumption.
                A Resource value without an underlying observation cannot be
                represented as Observed; assumed state is rejected or surfaces
                as Unknown.
- §7.2/NR-3     Observations carry source, time, and value. Source attribution
                is a SHOULD; measurability is a SHALL.
- §7.3          Observed / Unknown / Unavailable are distinct states and shall
                not be collapsed. Unobserved surfaces as Unknown (not a
                default value); observed-as-unreachable surfaces as
                Unavailable (not Unknown).
- §7.4          Measurement Surfaces (measurable data) and Availability
                Surfaces (reachability/availability facts) are explicitly
                distinguished and never merged.
- §10/NR-4      Observations carry age; staleness is recorded, never treated
                as invalidity — a stale observation remains retrievable and
                is marked stale rather than deleted or auto-invalidated.
- §11.3/NR-5    Conflicting observations may legitimately coexist; the
                architecture records observations and does not resolve
                conflicts (OQ-8 deferred).
- §11.5         Evaluation topology: local evaluation is Just-In-Time
                (Current); federated evaluation reflects latest advertised
                observation (Recent / Most Recently Known State) — federated
                data is never Guaranteed Current State.
- §11.6/NR-8    Observation federation SHALL NOT inherit integrity-weakening
                transport postures (e.g. the estate sync engine's
                ``verify_signatures=False`` posture) without explicit ADR-0105
                governance. Trust/integrity machinery is owned by ADR-0105;
                nothing here derives trust from observations.
- §12           Resource Filtering narrows candidate possibilities based on
                observations; it is NOT Selection / Resolution / Admission /
                Scheduling (ADR-0104). Output is reduced candidate
                possibilities only.
- §12.5         X7CP25/X7CP26 migration posture: environment attributes
                feeding compatibility gates either become observed Resources
                with source+time attribution or remain explicitly non-Resource
                compatibility inputs. No unattributed attribute silently
                becomes a Resource.
- §8.4          The declared ``resources`` Chord/Scena grammar block remains
                grammar-side (ADR-0106); it is never read as observed
                Resources.
- §13A          Resource is a new dimension additional to the four ratified
                ADR-0095 domains — never a collapse into Capability (ADR-0102),
                Trait, Constraint, or Identity.
- §4A NR-7      Resource observation/filtering cannot mutate Plugin Identity,
                Registry Identity, or Capability Identity.
- §8.3          Resource categories are extensible without modifying core
                architectural concepts (open/closed).
- §19 OQ-1      No RESOURCE registry category is introduced (deferral is a
                decision, not an omission).

Determinism posture: observation times are caller-supplied epoch floats;
machinery never reads the wall clock, keeping every freshness/federation
operation replayable.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping, Sequence

__all__ = [
    "RESOURCE_VOCABULARY_TERM",
    "DECLARED_RESOURCES_GRAMMAR_NOTE",
    "CORE_RESOURCE_CATEGORIES",
    "FEDERATED_FRESHNESS_LABEL",
    "LOCAL_FRESHNESS_LABEL",
    "ObservationState",
    "SurfaceClass",
    "EvaluationTopology",
    "FreshnessStatus",
    "ObservationSource",
    "Observation",
    "Resource",
    "ResourceRequirement",
    "FilterResult",
    "ObservationExchange",
    "NonResourceCompatibilityInput",
    "ResourceStateError",
    "ResourceObservationError",
    "ObservationTransportIntegrityError",
    "DeclaredObservedCollapseError",
    "ResourceFilteringBoundaryError",
    "register_resource_category",
    "resource_categories",
    "observation_age_seconds",
    "evaluate_freshness",
    "freshness_label",
    "assert_federated_not_current",
    "assert_observation_transport_governed",
    "assert_declared_not_observed",
    "explicit_non_resource_input",
    "assert_identities_unchanged",
    "ResourceFilter",
]


# §13A: Resource joins the ADR-0099-bound resolution vocabulary as a new
# addition; canonical definitions #8 Capability, #9 Trait, #10 Constraint
# remain untouched.
RESOURCE_VOCABULARY_TERM = "Resource"

# §8.4: the declared ``resources`` Chord/Scena grammar block is owned by
# ADR-0106 and stays decorative at the grammar/runtime seam. It is never a
# source of observed Resources.
DECLARED_RESOURCES_GRAMMAR_NOTE = (
    "the declared 'resources' grammar block (Chord/Scena) is ADR-0106-owned "
    "grammar, not observed Resource data (§8.4)"
)

# §8.3: core resource categories. Illustrative minimum; categories are
# extensible without modifying core concepts. §19 OQ-1: this is *not* a
# registry category model — no RegistryCategory member is introduced.
CORE_RESOURCE_CATEGORIES = (
    "compute",
    "memory",
    "storage",
    "gpu",
    "reachability",
)

# §11.5: topology ↔ freshness-label mapping. Local evaluation is Just-In-Time
# (Current); federated evaluation is Most Recently Known State (Recent).
LOCAL_FRESHNESS_LABEL = "current (just-in-time)"
FEDERATED_FRESHNESS_LABEL = "recent (most recently known state)"


class ResourceStateError(ValueError):
    """Raised when a Resource state transition violates §7.3 non-collapse."""


class ResourceObservationError(ValueError):
    """Raised when an observation violates NR-2/NR-3 attribution or measurability."""


class ObservationTransportIntegrityError(RuntimeError):
    """Raised when observation federation transport inherits an
    integrity-weakening posture without ADR-0105 governance (§11.6)."""


class DeclaredObservedCollapseError(RuntimeError):
    """Raised when declared grammar data is converted into observed Resources
    (§8.4 declared/observed separation violation)."""


class ResourceFilteringBoundaryError(RuntimeError):
    """Raised when resource filtering would leak into selection/resolution/
    admission/scheduling (§12.4, NR-6)."""


class ObservationState(str, Enum):
    """§7.3 state vocabulary. The three states are distinct and shall not be
    collapsed; each surfaces a different architectural reality."""

    OBSERVED = "observed"
    UNKNOWN = "unknown"
    UNAVAILABLE = "unavailable"


class SurfaceClass(str, Enum):
    """§7.4 surface-class distinction. Measurement Surfaces expose measurable
    data; Availability Surfaces expose reachability/availability facts. The
    classes are never merged."""

    MEASUREMENT = "measurement"
    AVAILABILITY = "availability"


class EvaluationTopology(str, Enum):
    """§11.5 evaluation topology: local Just-In-Time vs federated
    latest-advertised."""

    LOCAL_JIT = "local_jit"
    FEDERATED = "federated"


class FreshnessStatus(str, Enum):
    """§10 freshness recording. Staleness is a recorded status, never an
    invalidity; NO_OBSERVATION distinguishes "never observed" from "stale"."""

    CURRENT = "current"
    STALE = "stale"
    NO_OBSERVATION = "no-observation"


@dataclass(frozen=True)
class ObservationSource:
    """Observation source attribution (§7.2, NR-2/NR-3).

    Identifies where an observation came from. Deliberately carries **no**
    trust, integrity, or governance-consequence semantics (NR-8, §15): trust
    ownership remains with ADR-0105.
    """

    kind: str
    node: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.kind, str) or not self.kind.strip():
            raise ResourceObservationError("observation source kind must be a non-empty string")


@dataclass(frozen=True)
class Observation:
    """An observation record (§7.2, NR-2/NR-3): source, time, value, and the
    surface class it was taken against.

    ``time`` is a caller-supplied epoch float (determinism posture). Source
    attribution is a SHOULD per §7.2 but is enforced as REQUIRED here — an
    observation without a source cannot underwrite an Observed Resource
    state (NR-2), and the module refuses to mint unattributed observations.
    """

    value: Any
    time: float
    surface_class: SurfaceClass
    source: ObservationSource

    def __post_init__(self) -> None:
        if not isinstance(self.time, (int, float)):
            raise ResourceObservationError(
                "observation time must be a caller-supplied epoch number (determinism posture)"
            )
        if not isinstance(self.surface_class, SurfaceClass):
            raise ResourceObservationError(
                "observation surface class must be SurfaceClass.MEASUREMENT or AVAILABILITY (§7.4)"
            )
        if not isinstance(self.source, ObservationSource):
            raise ResourceObservationError(
                "observation requires source attribution (§7.2, NR-2/NR-3)"
            )
        if self.value is None:
            raise ResourceObservationError(
                "observation value must be present; use a Resource state of UNKNOWN or "
                "UNAVAILABLE rather than a null-valued observation (§7.3)"
            )


@dataclass(frozen=True)
class Resource:
    """A first-class Resource concept (§5.1, §4): an observed environmental
    attribute. Not a Capability, not a Trait (§13A anti-collapse), not an
    identity (§4A NR-7), not a Registry Object category (§19 OQ-1).

    State invariants (§7.3):

    - ``OBSERVED`` requires an observation record (NR-2: no value without an
      underlying observation can be represented as Observed);
    - ``UNKNOWN`` carries no observation — unobserved surfaces as Unknown,
      never as a default value;
    - ``UNAVAILABLE`` requires an availability-class observation —
      observed-as-unreachable surfaces as Unavailable, never as Unknown.

    Surface-class invariants (§7.4): a Measurement Surface exposes measurable
    data; an Availability Surface exposes reachability facts; the classes are
    never merged.
    """

    name: str
    surface_class: SurfaceClass
    state: ObservationState
    observation: Observation | None = None
    category: str = ""
    freshness: FreshnessStatus = FreshnessStatus.NO_OBSERVATION

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ResourceStateError("resource name must be a non-empty string")
        if not isinstance(self.surface_class, SurfaceClass):
            raise ResourceStateError("resource surface class must be a SurfaceClass (§7.4)")
        if not isinstance(self.state, ObservationState):
            raise ResourceStateError("resource state must be an ObservationState (§7.3)")
        if self.state is ObservationState.OBSERVED:
            if self.observation is None:
                raise ResourceStateError(
                    "an Observed Resource requires an underlying observation (NR-2): "
                    "a value without an observation cannot be represented as Observed"
                )
            if self.observation.surface_class is not self.surface_class:
                raise ResourceStateError(
                    "observation surface class does not match the resource surface class (§7.4)"
                )
        if self.state is ObservationState.UNKNOWN and self.observation is not None:
            raise ResourceStateError(
                "an Unknown Resource carries no observation (§7.3): unobserved surfaces as "
                "Unknown, not as a default value"
            )
        if self.state is ObservationState.UNAVAILABLE:
            if self.observation is None:
                raise ResourceStateError(
                    "an Unavailable Resource requires an availability observation (§7.3): "
                    "observed-as-unreachable surfaces as Unavailable, not Unknown"
                )
            if self.surface_class is not SurfaceClass.AVAILABILITY:
                raise ResourceStateError(
                    "Unavailable requires an Availability Surface (§7.4), got "
                    f"{self.surface_class}"
                )
            if self.observation.surface_class is not SurfaceClass.AVAILABILITY:
                raise ResourceStateError(
                    "Unavailable requires an availability-class observation (§7.4), got "
                    f"{self.observation.surface_class}"
                )
        if self.category and self.category not in CORE_RESOURCE_CATEGORIES and (
            self.category not in _EXTENSIBLE_RESOURCE_CATEGORIES
        ):
            raise ResourceStateError(
                f"resource category {self.category!r} is not a registered resource "
                "category (§8.3)"
            )

    def observed_value(self) -> Any:
        """Return the observed value. Raises for UNKNOWN/UNAVAILABLE states —
        there is no observed value to return, and fabricating one would
        collapse §7.3 states."""
        if self.state is not ObservationState.OBSERVED or self.observation is None:
            raise ResourceStateError(
                f"resource {self.name!r} is {self.state.value}; no observed value exists (§7.3)"
            )
        return self.observation.value


@dataclass(frozen=True)
class ResourceRequirement:
    """A stated resource requirement feeding Resource Filtering (§12.1).

    Expressed as ``attribute <operator> value`` against observed Resources
    (e.g. ``vram_free_bytes >= 25769803776`` for the §12.2 ``>= 24GB VRAM``
    illustration). Requirements are evaluated against observations only.
    """

    attribute: str
    operator: str
    value: Any

    def __post_init__(self) -> None:
        if not isinstance(self.attribute, str) or not self.attribute.strip():
            raise ResourceObservationError("resource requirement attribute must be non-empty")
        if self.operator not in (">=", "<=", ">", "<", "==", "!="):
            raise ResourceObservationError(
                f"unsupported resource requirement operator {self.operator!r}"
            )
        if self.operator in (">=", "<=", ">", "<") and not isinstance(self.value, (int, float)):
            raise ResourceObservationError(
                f"ordering operator {self.operator!r} requires a numeric threshold"
            )


@dataclass(frozen=True)
class FilterResult:
    """The output of Resource Filtering (§12.2–12.4): reduced candidate
    possibilities plus recorded exclusion reasons. The result is an input to
    the resolution pipeline (§14.1) — it is never a resolution outcome, and
    carries no selection, ordering authority, scheduling, or execution
    semantics."""

    requirement_attribute: str
    remaining_possibilities: tuple[str, ...]
    exclusions: tuple[str, ...] = ()
    stage: str = "resource-filtering"

    def __post_init__(self) -> None:
        if self.stage != "resource-filtering":
            raise ResourceFilteringBoundaryError(
                "filter results are reduced candidate possibilities only (§12.4)"
            )


class ObservationExchange:
    """Observation federation exchange surface (§11, §11.3, §11.4).

    Records observations contributed across nodes. Conflicting observations
    (Node A=X, Node B=Y) are both retained simultaneously (NR-5, RA-5); the
    architecture records observations and never resolves conflicts (OQ-8
    deferred). Observations carry their source and time attribution
    unchanged; the exchange mints nothing and resolves nothing.
    """

    def __init__(self, visibility: str = "federation") -> None:
        if visibility not in ("local", "federation"):
            raise ResourceObservationError(
                "observation exchange visibility must be 'local' or 'federation' (§11.4)"
            )
        self.visibility = visibility
        self._observations: dict[str, list[Observation]] = {}

    def record(self, resource_name: str, observation: Observation) -> None:
        if not isinstance(observation, Observation):
            raise ResourceObservationError("exchange records Observation records only")
        self._observations.setdefault(resource_name, []).append(observation)

    def observations(self, resource_name: str) -> tuple[Observation, ...]:
        """All recorded observations for a resource name, including conflicting
        ones. Conflicts are surfaced, never resolved (§11.3)."""
        return tuple(self._observations.get(resource_name, ()))

    def conflicting_values(self, resource_name: str) -> bool:
        """True when distinct recorded values coexist for one resource name —
        a legitimate state the architecture records rather than resolves."""
        values = {repr(observation.value) for observation in self.observations(resource_name)}
        return len(values) > 1


@dataclass(frozen=True)
class NonResourceCompatibilityInput:
    """§12.5 estate migration posture: an explicitly typed **non-Resource**
    compatibility input. Environment attributes feeding X7CP25/X7CP26-style
    gates either become attributed Resources (NR-2/NR-3) or are explicitly
    typed as non-Resource compatibility inputs — never silently unattributed
    attributes pretending to be Resources."""

    name: str
    value: Any
    non_resource: bool = True

    def __post_init__(self) -> None:
        if not self.non_resource:
            raise ResourceObservationError(
                "this carrier exists to mark inputs as explicitly non-Resource (§12.5)"
            )


def explicit_non_resource_input(name: str, value: Any) -> NonResourceCompatibilityInput:
    """Construct an explicitly typed non-Resource compatibility input (§12.5)."""
    return NonResourceCompatibilityInput(name=name, value=value)


_EXTENSIBLE_RESOURCE_CATEGORIES: set[str] = set()


def register_resource_category(name: str) -> None:
    """Register a new resource category without modifying core architectural
    concepts (§8.3 open/closed). Idempotent."""
    if not isinstance(name, str) or not name.strip():
        raise ResourceStateError("resource category name must be a non-empty string")
    _EXTENSIBLE_RESOURCE_CATEGORIES.add(name.strip())


def resource_categories() -> tuple[str, ...]:
    """All registered resource categories (core + extensible), sorted."""
    return tuple(sorted((*CORE_RESOURCE_CATEGORIES, *_EXTENSIBLE_RESOURCE_CATEGORIES)))


def observation_age_seconds(observation: Observation, now: float) -> float:
    """Observation age (§10, NR-4). ``now`` is caller-supplied (determinism
    posture); machinery never reads the wall clock."""
    if not isinstance(now, (int, float)):
        raise ResourceObservationError("freshness evaluation requires a caller-supplied 'now'")
    return float(now) - float(observation.time)


def evaluate_freshness(resource: Resource, now: float, max_age_seconds: float) -> FreshnessStatus:
    """Evaluate freshness for a Resource (§10, NR-4).

    A stale observation remains retrievable and is marked ``STALE`` — never
    deleted, never auto-invalidated (§10.3). Unknown/Unavailable resources
    without observations report ``NO_OBSERVATION``.
    """
    if resource.observation is None:
        return FreshnessStatus.NO_OBSERVATION
    age = observation_age_seconds(resource.observation, now)
    if age <= max_age_seconds:
        return FreshnessStatus.CURRENT
    return FreshnessStatus.STALE


def freshness_label(resource: Resource, topology: EvaluationTopology) -> str:
    """Topology ↔ freshness mapping (§11.5): local evaluation is Just-In-Time
    (Current); federated evaluation is Most Recently Known State (Recent).
    No code path may present federated data as Guaranteed Current State."""
    if topology is EvaluationTopology.LOCAL_JIT:
        return LOCAL_FRESHNESS_LABEL
    return FEDERATED_FRESHNESS_LABEL


def assert_federated_not_current(resource: Resource, topology: EvaluationTopology) -> None:
    """Guard: federated resources must never be labelled Guaranteed Current
    State (§11.5 golden criterion)."""
    if topology is EvaluationTopology.FEDERATED and resource.freshness is FreshnessStatus.CURRENT:
        raise ResourceStateError(
            "federated resource data is Most Recently Known State (§11.5); it must never "
            "be presented as Guaranteed Current State"
        )


def assert_observation_transport_governed(transport_config: Mapping[str, Any]) -> None:
    """Transport integrity guardrail (§11.6, NR-8).

    Observation federation transport must not silently inherit
    integrity-weakening postures from existing estate transport machinery.
    A transport configured with ``verify_signatures=False`` requires an
    explicit ``governance_record`` reference (ADR-0105 governance); anything
    else raises :class:`ObservationTransportIntegrityError`.
    """
    if not isinstance(transport_config, Mapping):
        raise ObservationTransportIntegrityError(
            "transport configuration must be a mapping to check for integrity postures"
        )
    if transport_config.get("verify_signatures") is False:
        governance_record = transport_config.get("governance_record")
        if not (isinstance(governance_record, str) and governance_record.strip()):
            raise ObservationTransportIntegrityError(
                "observation transport runs with verify_signatures=False without an explicit "
                "ADR-0105 governance record (§11.6): observation federation SHALL NOT inherit "
                "integrity-weakening transport postures without explicit governance"
            )


def assert_declared_not_observed(declared_block: Any) -> None:
    """Declared/observed separation guard (§8.4).

    The declared ``resources`` Chord/Scena grammar block is ADR-0106-owned
    grammar and is never convertible into observed Resources. Any attempt to
    hydrate, convert, or read it as observation data raises
    :class:`DeclaredObservedCollapseError`.
    """
    if declared_block is None:
        return
    raise DeclaredObservedCollapseError(
        f"declared grammar data cannot become observed Resource data: "
        f"{DECLARED_RESOURCES_GRAMMAR_NOTE}"
    )


def assert_identities_unchanged(
    before: Mapping[str, Any], after: Mapping[str, Any]
) -> None:
    """Identity-separation guard (§4A NR-7): resource observation and
    filtering operations cannot mutate Plugin Identity, Registry Identity, or
    Capability Identity. ``before``/``after`` mappings carry the identity
    fields observed across the operation; any difference raises."""
    identity_fields = (
        "plugin_identity",
        "plugin_version",
        "registry_object_identity",
        "capability",
    )
    for field_name in identity_fields:
        if field_name in before and field_name in after:
            if before[field_name] != after[field_name]:
                raise ResourceStateError(
                    f"identity field {field_name!r} changed across a resource operation "
                    "(§4A NR-7): resource observation/filtering cannot mutate identities"
                )


class ResourceFilter:
    """Resource Filtering stage (§12.1–12.4, NR-6).

    Narrows candidate possibilities based on Resource observations. For a
    requirement evaluated against each candidate's observed Resources:

    - a candidate whose observed value conforms remains;
    - a candidate whose observation does not conform is excluded (§12.2);
    - a candidate whose relevant Resource is Unknown or Unavailable cannot be
      confirmed against an observation and is excluded with a recorded reason
      (§12.4: filtering answers "which candidates remain plausible?" —
      plausibility requires an observation);
    - ordering is preserved; no scores, selection, resolution, admission, or
      scheduling are produced (§12.4).

    Candidates are mappings carrying ``candidate_identity`` and a ``resources``
    mapping of resource name → :class:`Resource`.
    """

    def filter(
        self,
        requirement: ResourceRequirement,
        candidates: Sequence[Mapping[str, Any]],
    ) -> FilterResult:
        remaining: list[str] = []
        exclusions: list[str] = []
        for index, candidate in enumerate(candidates):
            if not isinstance(candidate, Mapping):
                raise ResourceObservationError(
                    f"candidate at position {index} is not a metadata mapping"
                )
            identity = candidate.get("candidate_identity") or candidate.get(
                "registry_object_identity"
            )
            if not isinstance(identity, str) or not identity:
                exclusions.append(f"position {index}: candidate carries no identity reference")
                continue
            resources = candidate.get("resources") or {}
            if not isinstance(resources, Mapping):
                exclusions.append(f"{identity}: carries no resource observations to filter on")
                continue
            resource = resources.get(requirement.attribute)
            if resource is None:
                exclusions.append(
                    f"{identity}: no Resource observation for {requirement.attribute!r}"
                )
                continue
            if not isinstance(resource, Resource):
                exclusions.append(
                    f"{identity}: attribute {requirement.attribute!r} is not a Resource "
                    "(unattributed attributes never silently become Resources, §12.5)"
                )
                continue
            if resource.state is not ObservationState.OBSERVED or resource.observation is None:
                exclusions.append(
                    f"{identity}: {requirement.attribute!r} is {resource.state.value}; "
                    "filtering evaluates observations only (§12.1)"
                )
                continue
            observed = resource.observation.value
            if requirement.operator in (">=", "<=", ">", "<"):
                if not isinstance(observed, (int, float)):
                    exclusions.append(
                        f"{identity}: observed {requirement.attribute!r} value is not "
                        "numeric and cannot satisfy an ordering requirement"
                    )
                    continue
                conforming = {
                    ">=": observed >= requirement.value,
                    "<=": observed <= requirement.value,
                    ">": observed > requirement.value,
                    "<": observed < requirement.value,
                }[requirement.operator]
            else:
                conforming = (observed == requirement.value) if requirement.operator == "==" else (
                    observed != requirement.value
                )
            if conforming:
                remaining.append(identity)
            else:
                exclusions.append(
                    f"{identity}: observed {requirement.attribute!r}={observed!r} does not "
                    f"satisfy {requirement.operator}{requirement.value!r} (§12.2)"
                )
        return FilterResult(
            requirement_attribute=requirement.attribute,
            remaining_possibilities=tuple(remaining),
            exclusions=tuple(exclusions),
        )

    def assert_stage_boundary(self) -> None:
        """Structural boundary assertion (§12.4): filtering terminates at
        reduced candidate possibilities and carries no downstream-stage
        behaviour."""
        engine_api = [name for name in dir(self) if not name.startswith("_")]
        forbidden = ("select", "resolve", "admit", "execute", "schedule", "score", "rank")
        leaked = [name for name in forbidden if name in engine_api]
        if leaked:
            raise ResourceFilteringBoundaryError(
                f"resource filter exposes downstream-stage behaviour {leaked} (§12.4, ADR-0104)"
            )