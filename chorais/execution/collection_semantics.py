"""ECOS-CORE Stratum 5 — ADR-0106 Collection Semantics contract.

Implements the ADR-0106 collection, traversal, aggregation, projection and
query-evaluation-record contracts (Class A Runtime Only — expression layer):

- Collection as a first-class architectural concept (NR-2, §7.1): a
  language-level model supporting traversal, aggregation, projection and
  grouping (§7.2), with implementation-independent semantics (NR-3).
- Candidate Set separation (§7.3, P-1): collections may contain Candidate
  Sets (ADR-0104-owned); collections are not Candidate Sets.
- Two traversal models (NR-4, §8.4): unordered (All()-class — visits all,
  no ordering guarantee) and ordered (AllInOrder()-class — deterministic
  ordering via stable identity components per ADR-0100/0101, evaluated with
  an explicit ordering policy when supplied, the runtime ordering policy
  otherwise). Neither model is mandated. Ordered traversal is not frozen
  results, not replay, not historical reconstruction.
- Aggregation semantics (NR-8, §9): aggregation consumes collections and
  produces information; it never alters collection membership.
- Membership and projection semantics (§13): membership governs expression,
  not existence — collections and queries never create architectural
  objects; projection determines what is exposed, not what exists.
- Empty-set rule (authority directive): Empty Collection, No Valid
  Candidate, No Matching Resource and Execution Stopped are first-class
  outcomes; emptiness is never converted into a synthetic result or a
  fabricated candidate.
- Determinism and replay composition (§19D): query evaluation consumes
  recorded inputs frozen at consumption (composing the ADR-0105 §18B
  frozen-input mechanism); replay of query evaluation is a new evaluation,
  not result reconstruction.

Normative boundaries honoured:

- P-2  Traversal is not Selection: traversal explores; nothing here decides
       what proceeds (ADR-0104 owns Selection).
- P-3  Language filtering composes with ADR-0103 resource-filtered outputs;
       no filter operator is defined here (NR-7).
- P-4  Query is not Resolution: query evaluates information (read-through
       to ADR-0105 data, §12); resolution remains ADR-0104-owned.
- NR-5 Operator and aggregation meanings remain stable and deterministic
       (no ``hash()`` — hashlib only, PYTHONHASHSEED-safe).
- NR-6 No parallel vocabulary; no Filtering/Selection/Resolution/Trust
       redefinition (NR-7).

This module sits outside the RegistryHub (ADR-0097, §19A). Estate §19C
surfaces are consumed, not touched (see CORE-D2-ADR-0106-SURFACE-DISPOSITIONS.md).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from enum import Enum
from typing import Any, Callable, Mapping, Sequence

from chorais.execution.candidate_set_contract import (
    CandidateSet,
    CandidateSetLifecycle,
)
from chorais.execution.evaluation_records import (
    FrozenEvaluationInput,
    freeze_evaluation_inputs,
    verify_frozen_input_equality,
)
from chorais.execution.query_surface_contract import (
    QUERY_SURFACE_CONCEPT_FAMILIES,
)

__all__ = [
    "COLLECTION_IS_NOT_CANDIDATE_SET_NOTE",
    "ORDERED_TRAVERSAL_NOT_FROZEN_NOTE",
    "PROJECTION_EXPOSURE_NOTE",
    "EMPTY_SET_RULE_NOTE",
    "RUNTIME_ORDERING_POLICY_NAME",
    "AGGREGATION_OPERATIONS",
    "CollectionResultSemantics",
    "ResolutionOutcome",
    "TraversalModel",
    "CollectionContractError",
    "CollectionMembershipError",
    "CollectionMutationError",
    "EmptyCollectionFabricationError",
    "TraversalContractError",
    "AggregationContractError",
    "ProjectionContractError",
    "QueryEvaluationError",
    "MemberView",
    "Collection",
    "TraversalResult",
    "AggregationResult",
    "QueryEvaluationRecord",
    "empty_collection",
    "collection_over_candidate_set",
    "collection_containing_candidate_set",
    "collection_over_findings",
    "member_from_reference",
    "collection_result_semantics",
    "classify_resolution_outcome",
    "traverse_unordered",
    "traverse_ordered",
    "runtime_ordering_key",
    "explicit_ordering_key",
    "membership_signature",
    "aggregate",
    "project",
    "single_member",
    "assert_no_fabrication_from_empty",
    "assert_collection_is_not_candidate_set",
    "record_query_evaluation",
    "replay_query_evaluation",
]


# §7.3 / P-1: Candidate Sets remain owned by ADR-0104. Collections may
# contain Candidate Sets; collections are not Candidate Sets.
COLLECTION_IS_NOT_CANDIDATE_SET_NOTE = (
    "Collections may contain Candidate Sets; collections are not Candidate "
    "Sets (ADR-0106 §7.3, P-1). Candidate Set ownership remains ADR-0104; "
    "collection ownership is ADR-0106."
)

# §8.4: ordered traversal is not frozen results, not replay, not historical
# reconstruction. Query definitions may be frozen; collections are not
# frozen by virtue of ordered traversal.
ORDERED_TRAVERSAL_NOT_FROZEN_NOTE = (
    "Ordered traversal is not frozen results. Ordered traversal is not "
    "replay. Ordered traversal is not historical reconstruction. Query "
    "definitions may be frozen; collections are not frozen by virtue of "
    "ordered traversal (ADR-0106 §8.4)."
)

# §13.3: projection determines what information is exposed — not what exists.
PROJECTION_EXPOSURE_NOTE = (
    "Projection determines what information is exposed, not what exists "
    "(ADR-0106 §13.3). A projected view exposes existing members; it never "
    "creates one."
)

# Authority directive (empty-set rule): emptiness is first-class.
EMPTY_SET_RULE_NOTE = (
    "No Valid Candidate, No Matching Resource, Empty Collection and "
    "Execution Stopped are valid first-class outcomes; an empty result is "
    "never converted into a synthetic result or a fabricated candidate "
    "(ADR-0106 empty-set rule; ADR-0104 terminal-outcome posture)."
)

# §8.4: the runtime ordering policy is a consumed slot, not a ratified
# mechanism; its default key is the member's stable identity reference.
RUNTIME_ORDERING_POLICY_NAME = "runtime-stable-identity"

# §7.4: illustrative aggregation operation names — no syntax is ratified.
AGGREGATION_OPERATIONS: tuple[str, ...] = ("count", "describe", "group")


class CollectionResultSemantics(str, Enum):
    """Explicit collection result semantics (authority directive; §7, §13)."""

    SINGLE_RESULT = "SINGLE_RESULT"
    CANDIDATE_SET = "CANDIDATE_SET"
    COLLECTION_RESULT = "COLLECTION_RESULT"
    EMPTY_RESULT = "EMPTY_RESULT"


class ResolutionOutcome(str, Enum):
    """Resolution posture of a collection evaluation (Successful/Partial/No)."""

    SUCCESSFUL_RESOLUTION = "SUCCESSFUL_RESOLUTION"
    PARTIAL_RESOLUTION = "PARTIAL_RESOLUTION"
    NO_RESOLUTION = "NO_RESOLUTION"


class TraversalModel(str, Enum):
    """The two ratified traversal models (NR-4, §8.4). Both legitimate."""

    UNORDERED = "UNORDERED"  # All()-class: visits all; no ordering guarantee
    ORDERED = "ORDERED"  # AllInOrder()-class: deterministic ordering


class CollectionContractError(RuntimeError):
    """Raised when collection semantics are violated (§7, §13, NR-2/NR-3)."""


class CollectionMembershipError(CollectionContractError):
    """Raised when membership semantics are violated (§13.2)."""


class CollectionMutationError(CollectionContractError):
    """Raised when collection evaluation would create or mutate an object (§13.2)."""


class EmptyCollectionFabricationError(CollectionContractError):
    """Raised when emptiness would be converted into a fabricated member (empty-set rule)."""


class TraversalContractError(CollectionContractError):
    """Raised when traversal semantics are violated (§8, NR-4, P-2)."""


class AggregationContractError(CollectionContractError):
    """Raised when aggregation semantics are violated (§9, NR-8)."""


class ProjectionContractError(CollectionContractError):
    """Raised when projection semantics are violated (§13.3)."""


class QueryEvaluationError(CollectionContractError):
    """Raised when query-evaluation record semantics are violated (§19D)."""


@dataclass(frozen=True)
class MemberView:
    """A view over an existing member of a collection (§13.2).

    ``member_ref`` is the member's stable identity reference; ``family`` is
    the expressible concept family (§6.2) the member belongs to; ``member``
    is the pre-existing object itself, carried by reference. A view cannot
    be fabricated from a reference alone: an absent member object is refused
    loudly — views are expressive views over existing concepts; membership
    semantics govern expression, not existence (§13.2).
    """

    member_ref: str
    family: str
    member: Any

    def __post_init__(self) -> None:
        if not isinstance(self.member_ref, str) or not self.member_ref.strip():
            raise CollectionMembershipError(
                "member_ref must be a non-empty stable identity reference "
                "(§13.2): a view is a view over an existing member, and "
                "identity references are never minted here (ADR-0100 A5)"
            )
        if self.family not in QUERY_SURFACE_CONCEPT_FAMILIES:
            raise CollectionMembershipError(
                f"member family {self.family!r} is not an expressible concept "
                f"family {list(QUERY_SURFACE_CONCEPT_FAMILIES)} (§6.2)"
            )
        if self.member is None:
            raise CollectionMembershipError(
                f"member view for {self.member_ref!r} carries no member object: "
                "collections do not create architectural objects and a view "
                "cannot be fabricated from a reference alone (§13.2, "
                f"{EMPTY_SET_RULE_NOTE})"
            )


@dataclass(frozen=True)
class Collection:
    """A first-class collection: an expressive view over existing concepts
    (NR-2, §7.1, §13.2).

    Members are :class:`MemberView` instances over pre-existing objects; a
    collection may contain Candidate Sets (§7.3) without being one. The
    collection is immutable by construction (NR-3): evaluation never mutates
    membership, and no evaluation path creates, destroys or mutates an
    architectural object (§13.2).
    """

    members: tuple[MemberView, ...] = ()
    purpose: str = ""

    def __post_init__(self) -> None:
        for view in self.members:
            if not isinstance(view, MemberView):
                raise CollectionMembershipError(
                    "collection members must be MemberView instances over "
                    "existing objects (§13.2); got "
                    f"{type(view).__name__}"
                )
        if self.purpose and any(
            verb in self.purpose.lower().split()
            for verb in ("register", "create", "accept", "reject", "promote", "mutate")
        ):
            raise CollectionMutationError(
                "collection purpose declares a mutation verb; collections "
                "express, traverse and aggregate — they never create, mutate "
                "or own (§13.2)"
            )


def empty_collection(purpose: str = "") -> Collection:
    """Return the first-class empty collection (NR-5 posture; empty-set rule).

    Emptiness is a valid, representable outcome — never an error and never
    a prompt to fabricate members.
    """
    return Collection(members=(), purpose=purpose)


def member_from_reference(ref: str, family: str, member: Any) -> MemberView:
    """Build a member view over an existing member (§13.2).

    Refuses fabrication: a reference without an existing member object
    raises :class:`CollectionMembershipError` — expression over an identity
    string alone cannot conjure the object it names.
    """
    return MemberView(member_ref=ref, family=family, member=member)


def collection_over_candidate_set(
    candidate_set: CandidateSet,
    purpose: str = "",
) -> Collection:
    """Form a collection over an ADR-0104 Candidate Set (§7.3, §11 handoff).

    Realised candidates become member views over the existing
    :class:`Candidate` objects; REALISED_EMPTY yields the first-class empty
    collection. An UNREALISED candidate set is refused loudly: expression
    cannot realise a candidate set — realisation ownership remains ADR-0104
    (§7.3; traversal explores, it does not realise or select, P-2).
    """
    if candidate_set.lifecycle is CandidateSetLifecycle.UNREALISED:
        raise CollectionMembershipError(
            "collection formation over an UNREALISED candidate set is refused: "
            "expression cannot realise a candidate set; realisation remains "
            "ADR-0104-owned (§7.3, P-2). Traversal explores realised members."
        )
    views = tuple(
        MemberView(
            member_ref=candidate.reference,
            family="CANDIDATE",
            member=candidate,
        )
        for candidate in candidate_set.candidates
    )
    return Collection(members=views, purpose=purpose)


def collection_containing_candidate_set(
    candidate_set: CandidateSet,
    purpose: str = "",
) -> Collection:
    """Form a collection whose single member is a Candidate Set (§7.3).

    Collections may contain Candidate Sets: this wraps a realised candidate
    set as the single member view, yielding CANDIDATE_SET result semantics.
    The membership reference is a deterministic composite of the set's frozen
    ordering (stable identity components) — no identity is minted. UNREALISED
    sets are refused loudly (expression cannot realise, §7.3/P-2); a
    REALISED_EMPTY set wraps as an empty-candidate-set member, which remains
    a representable (empty-valued) member, never a fabricated one.
    """
    if candidate_set.lifecycle is CandidateSetLifecycle.UNREALISED:
        raise CollectionMembershipError(
            "candidate-set containment of an UNREALISED candidate set is "
            "refused: expression cannot realise a candidate set; realisation "
            "remains ADR-0104-owned (§7.3, P-2)"
        )
    if candidate_set.lifecycle is CandidateSetLifecycle.REALISED_EMPTY:
        ref = "REALISED_EMPTY-candidate-set"
    else:
        ref = "+".join(candidate_set.frozen_ordering)
    return Collection(
        members=(
            MemberView(member_ref=ref, family="CANDIDATE", member=candidate_set),
        ),
        purpose=purpose,
    )


def collection_over_findings(
    family: str,
    findings: Sequence[Any],
    ref_of: Callable[[Any], str] | None = None,
    purpose: str = "",
) -> Collection:
    """Form a collection over existing findings/records (§12 read-through).

    ``family`` must be an expressible concept family (§6.2). Findings are
    consumed by reference — never created, evaluated or altered (P-4, NR-7;
    ADR-0105 owns trust/integrity/provenance evaluation). ``ref_of`` maps a
    finding to its stable reference; the default reads a ``subject``
    attribute. A finding without a derivable reference is refused loudly.
    """
    if family not in QUERY_SURFACE_CONCEPT_FAMILIES:
        raise CollectionMembershipError(
            f"family {family!r} is not an expressible concept family (§6.2)"
        )
    extractor = ref_of or (lambda finding: getattr(finding, "subject", None))
    views = []
    for finding in findings:
        if finding is None:
            raise CollectionMembershipError(
                "collection formation refused a None finding: collections do "
                "not create architectural objects (§13.2)"
            )
        ref = extractor(finding)
        if not isinstance(ref, str) or not ref.strip():
            raise CollectionMembershipError(
                f"finding {type(finding).__name__} exposes no stable "
                "identity reference for collection membership (§13.2); "
                "supply ref_of with its identity accessor"
            )
        views.append(MemberView(member_ref=ref, family=family, member=finding))
    return Collection(members=tuple(views), purpose=purpose)


def collection_result_semantics(collection: Collection) -> CollectionResultSemantics:
    """Derive the explicit result semantics of a collection (§7, §13).

    Empty → EMPTY_RESULT; exactly one member → SINGLE_RESULT; a single
    Candidate Set member → CANDIDATE_SET; otherwise COLLECTION_RESULT.
    Every outcome is first-class; none is an error.
    """
    if not collection.members:
        return CollectionResultSemantics.EMPTY_RESULT
    if (
        len(collection.members) == 1
        and isinstance(collection.members[0].member, CandidateSet)
    ):
        return CollectionResultSemantics.CANDIDATE_SET
    if len(collection.members) == 1:
        return CollectionResultSemantics.SINGLE_RESULT
    return CollectionResultSemantics.COLLECTION_RESULT


def classify_resolution_outcome(
    found: int,
    expected: int | None = None,
) -> ResolutionOutcome:
    """Classify a Successful/Partial/No resolution posture (authority directive).

    ``found`` is the number of members a query resolved to. An expected
    count turns a shortfall into PARTIAL_RESOLUTION. Emptiness maps to
    NO_RESOLUTION — never to a fabricated candidate (empty-set rule).
    """
    if found < 0:
        raise CollectionContractError("found count must be non-negative")
    if found == 0:
        return ResolutionOutcome.NO_RESOLUTION
    if expected is not None:
        if expected < 0:
            raise CollectionContractError("expected count must be non-negative")
        if found < expected:
            return ResolutionOutcome.PARTIAL_RESOLUTION
    return ResolutionOutcome.SUCCESSFUL_RESOLUTION


def runtime_ordering_key(view: MemberView) -> str:
    """The runtime ordering key: the member's stable identity reference (§8.4).

    Ordering uses stable identity components consistent with ADR-0100/0101
    — the member reference itself — never ``hash()`` or list position.
    """
    return view.member_ref


def explicit_ordering_key(
    key_fn: Callable[[MemberView], str],
) -> Callable[[MemberView], str]:
    """Wrap an explicitly supplied ordering policy (§8.4).

    An explicit ordering policy overrides the runtime ordering policy. The
    policy must return a string key (stable, deterministic); non-string keys
    are refused loudly.
    """

    def keyed(view: MemberView) -> str:
        value = key_fn(view)
        if not isinstance(value, str):
            raise TraversalContractError(
                "ordering policies must produce string keys over stable "
                "identity components (§8.4); got "
                f"{type(value).__name__}"
            )
        return value

    return keyed


def traverse_unordered(collection: Collection) -> "TraversalResult":
    """Unordered traversal (All()-class, §8.4): visits all members.

    No ordering guarantee is asserted: the recorded visit order is the
    collection's stored membership sequence and carries no promise. Traversal
    explores; it does not select (P-2) and never mutates membership (§13.2).
    """
    visit_order = tuple(view.member_ref for view in collection.members)
    return TraversalResult(
        model=TraversalModel.UNORDERED,
        ordering_guaranteed=False,
        visit_order=visit_order,
        note=(
            "Unordered traversal visits all realised members; ordering is "
            "not guaranteed (§8.4)."
        ),
    )


def traverse_ordered(
    collection_or_source: "Collection | Callable[[], Collection]",
    policy: Callable[[MemberView], str] | None = None,
) -> "TraversalResult":
    """Ordered traversal (AllInOrder()-class, §8.4): deterministic ordering.

    ``policy`` is the explicit ordering policy when supplied (overriding the
    runtime ordering policy); otherwise the runtime ordering policy applies
    (stable identity references). ``collection_or_source`` may be a live
    view source callable: each traversal re-reads the underlying members, so
    post-traversal changes are reflected by a subsequent traversal — ordered
    traversal is not frozen results (§8.4,
    ORDERED_TRAVERSAL_NOT_FROZEN_NOTE). Ordering is deterministic across
    runs: the same members always yield the same visiting order (NR-4).
    """
    collection = collection_or_source() if callable(collection_or_source) else collection_or_source
    if not isinstance(collection, Collection):
        raise TraversalContractError(
            "ordered traversal requires a Collection or a live collection "
            "source callable (§8.4)"
        )
    key_fn = policy or runtime_ordering_key
    ordered_views = sorted(collection.members, key=key_fn)
    visit_order = tuple(view.member_ref for view in ordered_views)
    return TraversalResult(
        model=TraversalModel.ORDERED,
        ordering_guaranteed=True,
        visit_order=visit_order,
        note=(
            "Ordered traversal uses deterministic ordering over stable "
            "identity components (§8.4). " + ORDERED_TRAVERSAL_NOT_FROZEN_NOTE
        ),
    )


@dataclass(frozen=True)
class TraversalResult:
    """The record of one traversal (§8). Traversal explores (P-2)."""

    model: TraversalModel
    ordering_guaranteed: bool
    visit_order: tuple[str, ...]
    note: str = ""

    def __post_init__(self) -> None:
        if self.model is TraversalModel.ORDERED and not self.ordering_guaranteed:
            raise TraversalContractError(
                "an ordered traversal result must record its ordering "
                "guarantee (§8.4, NR-4)"
            )
        if self.model is TraversalModel.UNORDERED and self.ordering_guaranteed:
            raise TraversalContractError(
                "an unordered traversal must not assert an ordering "
                "guarantee (§8.4): the unordered model is legitimate and "
                "distinct (NR-4)"
            )


def membership_signature(collection: Collection) -> str:
    """Deterministic membership signature (NR-8 verification aid).

    Canonical JSON over sorted ``(member_ref, family)`` pairs, hashed with
    SHA-256 (never ``hash()`` — PYTHONHASHSEED-safe, §19A determinism).
    """
    pairs = sorted((view.member_ref, view.family) for view in collection.members)
    payload = json.dumps(pairs, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class AggregationResult:
    """Derived information from aggregation (§9, NR-8).

    Aggregation produces information; governance produces consequences (§9.3
    — outside ADR-0106). The result carries no collection and no members:
    aggregation cannot alter collection membership (NR-8) because it returns
    no membership at all.
    """

    operation: str
    derived: Mapping[str, Any]
    source_membership_signature: str

    def __post_init__(self) -> None:
        if self.operation not in AGGREGATION_OPERATIONS:
            raise AggregationContractError(
                f"aggregation operation {self.operation!r} is not an "
                f"illustrative operation {list(AGGREGATION_OPERATIONS)} "
                "(§7.4: no syntax is ratified)"
            )
        if not isinstance(self.derived, Mapping):
            raise AggregationContractError(
                "aggregation derives information (§9.2); derived must be a "
                "mapping"
            )


def aggregate(
    collection: Collection,
    operation: str,
    key: Callable[[MemberView], str] | None = None,
) -> AggregationResult:
    """Aggregate over a collection (§9, NR-8): consume, derive, never mutate.

    Membership is bit-identical before and after aggregation (the collection
    is immutable by construction, and the result carries no membership).
    Operation names are illustrative; no syntax is ratified (§7.4).
    """
    if operation not in AGGREGATION_OPERATIONS:
        raise AggregationContractError(
            f"aggregation operation {operation!r} is not an illustrative "
            f"operation {list(AGGREGATION_OPERATIONS)} (§7.4)"
        )
    signature = membership_signature(collection)
    if operation == "count":
        derived: dict[str, Any] = {"count": len(collection.members)}
    elif operation == "describe":
        derived = {
            "members": sorted(view.member_ref for view in collection.members),
            "families": sorted({view.family for view in collection.members}),
        }
    else:  # group
        grouping_key = key or (lambda view: view.family)
        groups: dict[str, list[str]] = {}
        for view in collection.members:
            group_name = grouping_key(view)
            if not isinstance(group_name, str) or not group_name.strip():
                raise AggregationContractError(
                    "grouping keys must be non-empty strings (§9)"
                )
            groups.setdefault(group_name, []).append(view.member_ref)
        derived = {
            group: tuple(sorted(refs)) for group, refs in sorted(groups.items())
        }
    return AggregationResult(
        operation=operation,
        derived=derived,
        source_membership_signature=signature,
    )


def project(collection: Collection, attribute: str) -> tuple[Any, ...]:
    """Project a member attribute across the collection (§13.3, NR-8).

    Projection determines what is exposed, not what exists (PROJECTION_EXPOSURE_NOTE).
    An empty collection projects to an empty tuple (empty-set rule). A
    member lacking the attribute is refused loudly — unexposed information
    is never fabricated as a value.
    """
    if not isinstance(attribute, str) or not attribute.strip():
        raise ProjectionContractError("projection attribute must be non-empty (§13.3)")
    projected: list[Any] = []
    for view in collection.members:
        if not hasattr(view.member, attribute):
            raise ProjectionContractError(
                f"member {view.member_ref!r} does not expose {attribute!r}; "
                f"{PROJECTION_EXPOSURE_NOTE}"
            )
        projected.append(getattr(view.member, attribute))
    return tuple(projected)


def single_member(collection: Collection) -> MemberView:
    """Return the single member of a single-result collection.

    Enforces the single-result contract loudly: an empty collection refuses
    to fabricate a member (empty-set rule); a multi-member collection
    refuses ambiguity. This is the executable form of SINGLE_RESULT semantics.
    """
    if not collection.members:
        raise EmptyCollectionFabricationError(
            f"single-result extraction over an empty collection is refused: "
            f"{EMPTY_SET_RULE_NOTE}"
        )
    if len(collection.members) != 1:
        raise CollectionContractError(
            f"single-result extraction requires exactly one member; got "
            f"{len(collection.members)} (SINGLE_RESULT semantics)"
        )
    return collection.members[0]


def assert_no_fabrication_from_empty(collection: Collection) -> None:
    """Guard: emptiness is never converted into a fabricated member.

    Invoked wherever a derivation from an empty collection could otherwise
    synthesise a result. Always raises on an empty collection — the guard's
    refusal *is* the empty-set rule made executable.
    """
    if not collection.members:
        raise EmptyCollectionFabricationError(
            f"derivation over an empty collection cannot produce a member: "
            f"{EMPTY_SET_RULE_NOTE}"
        )


def assert_collection_is_not_candidate_set(collection: Collection) -> None:
    """Guard: a collection is never a Candidate Set (§7.3, P-1).

    Type confusion between the ADR-0106 collection model and the ADR-0104
    candidate-set model is refused loudly; collections may contain Candidate
    Sets as members but never take their semantics.
    """
    if isinstance(collection, CandidateSet):
        raise CollectionContractError(
            f"{COLLECTION_IS_NOT_CANDIDATE_SET_NOTE}"
        )
    for view in collection.members:
        if isinstance(view, CandidateSet):
            raise CollectionContractError(
                "collection membership entries are MemberView instances; a "
                f"raw CandidateSet cannot be a membership entry (§7.3). "
                f"{COLLECTION_IS_NOT_CANDIDATE_SET_NOTE}"
            )


@dataclass(frozen=True)
class QueryEvaluationRecord:
    """The record of one query evaluation (§19D).

    Query, traversal, aggregation and operator evaluation consume recorded
    inputs frozen at the point of consumption (composing the ADR-0105 §18B
    frozen-input mechanism). The record is immutable history; replay of
    query evaluation is a **new evaluation**, not result reconstruction
    (§19D). Replay identity remains ADR-0096-owned; no alternate replay
    logic is introduced here.
    """

    expression: str
    consumed_refs: tuple[str, ...]
    frozen_input: FrozenEvaluationInput | None
    traversal_model: TraversalModel
    ordering_policy_name: str
    result_semantics: CollectionResultSemantics
    resolution_outcome: ResolutionOutcome
    membership_signature_value: str
    evaluation_digest: str
    notes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.expression, str) or not self.expression.strip():
            raise QueryEvaluationError("query expression must be non-empty (§19D)")
        if not self.evaluation_digest:
            raise QueryEvaluationError(
                "query evaluation records carry a deterministic digest (§19D)"
            )


def _canonical_digest(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), default=repr)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def record_query_evaluation(
    collection: Collection,
    *,
    expression: str,
    traversal_model: TraversalModel = TraversalModel.ORDERED,
    ordering_policy_name: str = RUNTIME_ORDERING_POLICY_NAME,
    expected_count: int | None = None,
) -> QueryEvaluationRecord:
    """Record one query evaluation with frozen consumed inputs (§19D).

    Non-empty collections freeze their member references at consumption via
    the ADR-0105 frozen-input mechanism; an empty collection records no
    frozen input (there is nothing consumed to freeze — emptiness remains
    first-class, empty-set rule). The record's digest is deterministic over
    the recorded fields.
    """
    refs = tuple(sorted(view.member_ref for view in collection.members))
    frozen: FrozenEvaluationInput | None = None
    notes: list[str] = []
    if refs:
        frozen = freeze_evaluation_inputs(refs)
    else:
        notes.append(
            "empty collection: no inputs consumed, none frozen "
            f"({EMPTY_SET_RULE_NOTE})"
        )
    result_semantics = collection_result_semantics(collection)
    outcome = classify_resolution_outcome(len(collection.members), expected_count)
    signature = membership_signature(collection)
    digest = _canonical_digest(
        {
            "expression": expression,
            "consumed_refs": list(refs),
            "traversal_model": traversal_model.value,
            "ordering_policy_name": ordering_policy_name,
            "result_semantics": result_semantics.value,
            "resolution_outcome": outcome.value,
            "membership_signature": signature,
        }
    )
    return QueryEvaluationRecord(
        expression=expression,
        consumed_refs=refs,
        frozen_input=frozen,
        traversal_model=traversal_model,
        ordering_policy_name=ordering_policy_name,
        result_semantics=result_semantics,
        resolution_outcome=outcome,
        membership_signature_value=signature,
        evaluation_digest=digest,
        notes=tuple(notes),
    )


def replay_query_evaluation(
    record: QueryEvaluationRecord,
    collection: Collection,
) -> tuple[QueryEvaluationRecord, bool]:
    """Replay a query evaluation as a **new evaluation** (§19D).

    The current collection is re-evaluated against the recorded frozen
    inputs (verify, not recompute — ADR-0105 §18B posture). Returns the new
    evaluation record and whether the consumed inputs still verify against
    the recording. Replay identity remains ADR-0096-owned; replay of query
    evaluation is never historical result reconstruction.
    """
    fresh = record_query_evaluation(
        collection,
        expression=record.expression,
        traversal_model=record.traversal_model,
        ordering_policy_name=record.ordering_policy_name,
    )
    matches = True
    if record.frozen_input is not None:
        matches = verify_frozen_input_equality(record.frozen_input, fresh.consumed_refs)
    elif fresh.consumed_refs:
        matches = False
    return fresh, matches