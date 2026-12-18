"""WS6-D D2-L2 (COMMISSION-02 §7): predicate-filtered uses resolution.

Implements the authorised candidate-discovery, typed predicate-filtering and
selection-policy carriage contract for ``uses`` dependencies carrying a
``predicate`` operand dict and/or a ``select_policy`` reference (IMP-02,
IMP-03). The IR carriage lives in ``chord/ir/builder.py``
(``_build_chorus_uses``) and ``chord/ir/types.py`` (``DependencyIR``); this
module performs the runtime resolution against the existing registry hub.

Mandatory design requirements honoured here (COMMISSION-02 §7.2):

- Typed predicate evaluation: every operand dispatches on Chord's typed-value
  model. There is no implicit coercion of any kind — in particular Python's
  ``True == 1`` equivalence is never allowed to leak into Chord equality.
- Explicit Registry object types: ``persona`` deps resolve through
  ``hub.get_persona`` and ``cluster`` deps through ``hub.get_cluster``, so the
  accepted admission/enforcement hooks on ``hub.get_entry`` always run
  (L2-AC07). This module never touches a registry's storage directly and
  never mutates Registry state.
- Deterministic candidate sets: registry keys are discovered via the
  registry's own ``list()`` and processed in sorted order. The same registry
  state always yields the same resolution and the same evidence record.
- Versioned selection-policy references: ``select_policy`` is carriage only.
  No policy registry and no policy execution exists at L2 — a carried policy
  never selects a candidate, and ambiguity is never silently resolved
  (L2-AC06). Policy execution remains D3-deferred.
- No silent first-match, no random selection: a resolution succeeds only when
  exactly one candidate survives; zero or multiple survivors are explicit
  typed failures.
- Resolution-event provenance: every resolution returns a JSON-safe
  :class:`UsesResolutionRecord` naming the candidates considered, the
  predicate outcome basis and the resolved identity, suitable for hydration
  journalling and historical replay without Registry rediscovery.

PPRST/lexical-symbol separation (COMMISSION-02 §5.4): predicate references
resolve ONLY against candidate payload attributes (the resolved Registry
object's own dict surface). They never touch WS-3 stage bindings, lexical
bindings or PPRST authored identities, and this module never creates a second
reference resolver.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Mapping

from chorais.runtime.errors import TypedRuntimeError

__all__ = [
    "UsesResolutionError",
    "UsesCandidateNotFoundError",
    "UsesAmbiguousCandidateError",
    "UsesPredicateTypeError",
    "UsesMissingAttributeError",
    "UsesResolutionInputError",
    "UsesResolutionRecord",
    "resolve_uses_dependency",
    "evaluate_uses_predicate",
]


# ---------------------------------------------------------------------------
# Typed error model (chorais/runtime/errors.py conventions)
# ---------------------------------------------------------------------------
class UsesResolutionError(TypedRuntimeError):
    """Base typed error for predicate-filtered uses resolution."""

    def __init__(
        self,
        *,
        error_code: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code=error_code,
            error_type="uses_resolution_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class UsesCandidateNotFoundError(UsesResolutionError):
    """No candidate survived discovery, version matching or filtering.

    ``details["stage"]`` records where the set emptied:
    ``"discovery"`` (no registry keys at all), ``"name"`` (no key shares the
    dependency's name), ``"version"`` (name matches exist but no version
    equivalent) or ``"predicate"`` (candidates existed but none satisfied the
    predicate). Never coerced into a silent first-match.
    """

    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="uses_candidate_not_found",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class UsesAmbiguousCandidateError(UsesResolutionError):
    """More than one candidate survived; selection is never silent.

    Raised even when a selection policy is carried: policy carriage (L2) is
    distinct from policy execution (D3-deferred), so a carried policy cannot
    pick a winner. Deterministic remediation is an Authority-side concern.
    """

    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="uses_ambiguous_candidate",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class UsesPredicateTypeError(UsesResolutionError):
    """A predicate operand or operator received an invalid type.

    Fixed typed-equality oracle (D2 Addendum-02 §3 / COMMISSION-02 §8.3):
    numeric int/float comparisons are exact and uncoerced; Boolean, string
    and null values never compare equal to numbers; ordering operators accept
    numbers only; ``and``/``or``/``not`` accept Booleans only (no truthiness).
    """

    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="uses_predicate_type_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class UsesMissingAttributeError(UsesResolutionError):
    """A predicate reference walked off the candidate payload surface.

    Fail-closed by design: a predicate referencing an attribute a candidate
    does not carry is an authoring error, not a filter-out, so resolution
    stops with a typed error instead of silently excluding the candidate.
    """

    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="uses_missing_attribute",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class UsesResolutionInputError(UsesResolutionError):
    """Malformed resolution input: unknown dependency type, invalid policy
    reference spelling, registry/list inconsistency or unsupported operand
    shape that the carriage validator should already have rejected."""

    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="uses_resolution_input_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


# ---------------------------------------------------------------------------
# Resolution evidence record
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class UsesResolutionRecord:
    """JSON-safe provenance record for one predicate-filtered resolution.

    Carried onto the hydrated persona context and journalled with it, so
    historical replay reconstructs the resolved identity from evidence alone
    (no Registry rediscovery at replay time).
    """

    dependency_type: str
    name: str
    version: str
    alias: str
    category: str
    candidates_considered: tuple[str, ...]
    name_matches: tuple[str, ...]
    version_matches: tuple[str, ...]
    matching_candidates: tuple[str, ...]
    resolved_key: str
    resolution_basis: str  # "unique_predicate_match" | "unique_version_match"
    select_policy: str | None
    predicate: dict[str, Any] | None

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "dependency_type": self.dependency_type,
            "name": self.name,
            "version": self.version,
            "alias": self.alias,
            "category": self.category,
            "candidates_considered": list(self.candidates_considered),
            "name_matches": list(self.name_matches),
            "version_matches": list(self.version_matches),
            "matching_candidates": list(self.matching_candidates),
            "resolved_key": self.resolved_key,
            "resolution_basis": self.resolution_basis,
            "select_policy": self.select_policy,
            "predicate": self.predicate,
        }

    def to_canonical_json(self) -> str:
        import json

        return json.dumps(self.to_canonical_dict(), sort_keys=True, indent=2)


# ---------------------------------------------------------------------------
# Category routing
# ---------------------------------------------------------------------------
_CATEGORY_ACCESSORS: dict[str, tuple[str, str]] = {
    # dependency_type -> (registry category, hub typed-accessor method name).
    # Typed accessors run the accepted hub.get_entry enforcement hooks, so
    # candidate payload fetches never bypass governance admission (L2-AC07).
    "persona": ("personas", "get_persona"),
    "cluster": ("clusters", "get_cluster"),
}


def _registry_accessor(hub: Any, dep_type: str) -> tuple[str, Callable[[str], dict]]:
    if not isinstance(dep_type, str) or dep_type not in _CATEGORY_ACCESSORS:
        raise UsesResolutionInputError(
            message=(
                f"predicate-filtered uses supports only 'persona' and 'cluster' "
                f"dependency types, got {dep_type!r}"
            ),
            details={"dependency_type": dep_type},
        )
    category, accessor_name = _CATEGORY_ACCESSORS[dep_type]
    accessor = getattr(hub, accessor_name, None)
    if not callable(accessor):
        raise UsesResolutionInputError(
            message=f"registry hub does not provide the typed accessor '{accessor_name}'",
            details={"category": category, "accessor": accessor_name},
        )
    return category, accessor


def _version_equivalents_for(version: str) -> list[str]:
    """Version-variant spellings for matching (ADR-0152 D-E / ADR-0153 D-4).

    Delegates to the single accepted implementation in
    ``cognition.registry.resolve`` so ``1.0`` ≡ ``1.0.0`` trailing-zero
    equivalence keeps one source of truth across resolution scopes. Pure and
    deterministic; ``1.2.3`` is never equivalent to ``1.2``.
    """
    from cognition.registry.resolve import _version_equivalents

    return _version_equivalents(version)


def _split_registry_key(key: str) -> tuple[str, str]:
    """Split a ``name@version`` registry key deterministically."""
    name, sep, version = str(key).rpartition("@")
    if not sep:
        return str(key), ""
    return name, version


def _validate_policy_carriage(select_policy: str | None) -> None:
    """Re-validate the versioned policy reference spelling at resolution time.

    Carriage validation already ran in the IR builder; this belt-and-braces
    check keeps runtime resolution fail-closed even for programmatically
    constructed DependencyIR values. Exactly one ``@`` with non-empty
    name and version components is required.
    """
    if select_policy is None:
        return
    if not isinstance(select_policy, str) or not select_policy.strip():
        raise UsesResolutionInputError(
            message="selection policy carriage must be a non-empty string",
            details={"select_policy": select_policy},
        )
    if select_policy.count("@") != 1:
        raise UsesResolutionInputError(
            message=(
                f"selection policy reference '{select_policy}' must be a "
                "versioned reference of the form 'name@version'"
            ),
            details={"select_policy": select_policy},
        )
    policy_name, _, policy_version = select_policy.partition("@")
    if not policy_name.strip() or not policy_version.strip():
        raise UsesResolutionInputError(
            message=(
                f"selection policy reference '{select_policy}' must carry "
                "non-empty name and version components"
            ),
            details={"select_policy": select_policy},
        )


# ---------------------------------------------------------------------------
# Typed predicate evaluation
# ---------------------------------------------------------------------------
def _is_chord_number(value: Any) -> bool:
    """Chord numbers are Python int/float — never bool."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _type_category(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    return type(value).__name__


def _evaluate_literal(operand: Mapping[str, Any], candidate_key: str | None) -> Any:
    value_type = operand.get("value_type")
    value = operand.get("value")
    if value_type == "null":
        return None
    if value_type == "boolean":
        if not isinstance(value, bool):
            raise UsesPredicateTypeError(
                message="boolean literal operand carries a non-boolean value",
                details={"value_type": value_type, "value": value, "candidate": candidate_key},
            )
        return value
    if value_type == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            raise UsesPredicateTypeError(
                message="integer literal operand carries a non-integer value",
                details={"value_type": value_type, "value": value, "candidate": candidate_key},
            )
        return value
    if value_type == "number":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise UsesPredicateTypeError(
                message="number literal operand carries a non-numeric value",
                details={"value_type": value_type, "value": value, "candidate": candidate_key},
            )
        if not math.isfinite(float(value)):
            raise UsesPredicateTypeError(
                message="non-finite numeric values are rejected (finite-number validation)",
                details={"value": value, "candidate": candidate_key},
            )
        return value
    if value_type == "string":
        if not isinstance(value, str):
            raise UsesPredicateTypeError(
                message="string literal operand carries a non-string value",
                details={"value_type": value_type, "value": value, "candidate": candidate_key},
            )
        return value
    raise UsesResolutionInputError(
        message=f"unknown predicate literal value_type {value_type!r}",
        details={"value_type": value_type, "candidate": candidate_key},
    )


def _evaluate_reference(operand: Mapping[str, Any], payload: Mapping[str, Any], candidate_key: str | None) -> Any:
    path = operand.get("path") or []
    kinds = operand.get("segment_kinds") or []
    if not isinstance(path, list) or not path:
        raise UsesResolutionInputError(
            message="reference operand must carry a non-empty path list",
            details={"operand": dict(operand), "candidate": candidate_key},
        )
    if any(kind != "field" for kind in kinds):
        raise UsesPredicateTypeError(
            message=(
                "index segments are not supported in candidate-attribute "
                "references (candidate payloads are attribute surfaces, not "
                "stage bindings)"
            ),
            details={"segment_kinds": list(kinds), "candidate": candidate_key},
        )
    node: Any = payload
    walked: list[str] = []
    for raw_segment in path:
        segment = str(raw_segment)
        walked.append(segment)
        if not isinstance(node, Mapping) or segment not in node:
            raise UsesMissingAttributeError(
                message=(
                    f"candidate attribute path '{'.'.join(str(s) for s in path)}' "
                    f"does not resolve on the candidate payload "
                    f"(missing at '{segment}')"
                ),
                details={
                    "path": [str(s) for s in path],
                    "resolved_prefix": walked[:-1],
                    "missing_segment": segment,
                    "candidate": candidate_key,
                },
            )
        node = node[segment]
    return node


_COMPARISON_OPS = frozenset({"==", "!=", "<", "<=", ">", ">="})
_BOOLEAN_FOLD_OPS = frozenset({"and", "or"})


def _typed_equal(left: Any, right: Any, candidate_key: str | None) -> bool:
    # Numbers (int/float, never bool) compare exactly: 3 == 3.0 is true and
    # -0.0 == 0.0 is true. Non-finite payload values are rejected outright.
    if _is_chord_number(left) and _is_chord_number(right):
        if not math.isfinite(float(left)) or not math.isfinite(float(right)):
            raise UsesPredicateTypeError(
                message="non-finite numeric values cannot participate in comparison",
                details={"left": left, "right": right, "candidate": candidate_key},
            )
        return left == right
    if left is None and right is None:
        return True
    if isinstance(left, bool) and isinstance(right, bool):
        return left == right
    if isinstance(left, str) and isinstance(right, str):
        return left == right
    # Fixed typed-equality oracle: cross-category comparisons (including
    # Boolean==number, string==number and null==non-null) are explicit type
    # errors — never implicit coercion, never Python's True == 1.
    raise UsesPredicateTypeError(
        message=(
            f"cannot compare values of different types: "
            f"{_type_category(left)} == {_type_category(right)} is not a "
            "valid typed comparison (no implicit coercion)"
        ),
        details={
            "left_type": _type_category(left),
            "right_type": _type_category(right),
            "candidate": candidate_key,
        },
    )


def _typed_order(op: str, left: Any, right: Any, candidate_key: str | None) -> bool:
    if not (_is_chord_number(left) and _is_chord_number(right)):
        raise UsesPredicateTypeError(
            message=(
                f"ordering operator '{op}' accepts numeric operands only; "
                f"got {_type_category(left)} and {_type_category(right)}"
            ),
            details={
                "op": op,
                "left_type": _type_category(left),
                "right_type": _type_category(right),
                "candidate": candidate_key,
            },
        )
    if not math.isfinite(float(left)) or not math.isfinite(float(right)):
        raise UsesPredicateTypeError(
            message="non-finite numeric values cannot participate in comparison",
            details={"left": left, "right": right, "candidate": candidate_key},
        )
    if op == "<":
        return left < right
    if op == "<=":
        return left <= right
    if op == ">":
        return left > right
    if op == ">=":
        return left >= right
    raise UsesResolutionInputError(message=f"unknown comparison operator {op!r}")


def evaluate_uses_predicate(
    operand: Any,
    payload: Mapping[str, Any],
    *,
    candidate_key: str | None = None,
) -> Any:
    """Evaluate one typed predicate operand against a candidate payload.

    Deterministic, side-effect free and typed end to end. Returns the
    operand's Chord value (booleans for expressions); type violations raise
    the matching typed error. All operands of a fold expression are evaluated
    (no short-circuit) so operand type errors always surface deterministically.
    """
    if not isinstance(operand, Mapping):
        raise UsesResolutionInputError(
            message=f"predicate operand must be a dict, got {type(operand).__name__}",
            details={"candidate": candidate_key},
        )
    operand_type = operand.get("type")
    if operand_type == "literal":
        return _evaluate_literal(operand, candidate_key)
    if operand_type == "reference":
        return _evaluate_reference(operand, payload, candidate_key)
    if operand_type == "expression":
        op = operand.get("op")
        operands = operand.get("operands") or []
        if not isinstance(operands, list) or not operands:
            raise UsesResolutionInputError(
                message=f"expression operand {op!r} must carry a non-empty operand list",
                details={"op": op, "candidate": candidate_key},
            )
        if op in _BOOLEAN_FOLD_OPS:
            values = [
                evaluate_uses_predicate(child, payload, candidate_key=candidate_key)
                for child in operands
            ]
            for value in values:
                if not isinstance(value, bool):
                    raise UsesPredicateTypeError(
                        message=(
                            f"boolean operator '{op}' accepts Boolean operands "
                            f"only (no truthiness); got {_type_category(value)}"
                        ),
                        details={"op": op, "candidate": candidate_key},
                    )
            if op == "and":
                return all(values)
            return any(values)
        if op == "not":
            if len(operands) != 1:
                raise UsesResolutionInputError(
                    message="boolean operator 'not' takes exactly one operand",
                    details={"op": op, "candidate": candidate_key},
                )
            value = evaluate_uses_predicate(operands[0], payload, candidate_key=candidate_key)
            if not isinstance(value, bool):
                raise UsesPredicateTypeError(
                    message=(
                        f"boolean operator 'not' accepts a Boolean operand only "
                        f"(no truthiness); got {_type_category(value)}"
                    ),
                    details={"op": op, "candidate": candidate_key},
                )
            return not value
        if op in _COMPARISON_OPS:
            if len(operands) != 2:
                raise UsesResolutionInputError(
                    message=(
                        f"comparison operator '{op}' takes exactly two operands; "
                        f"chained comparisons are not supported at D2-L2"
                    ),
                    details={"op": op, "operand_count": len(operands), "candidate": candidate_key},
                )
            left = evaluate_uses_predicate(operands[0], payload, candidate_key=candidate_key)
            right = evaluate_uses_predicate(operands[1], payload, candidate_key=candidate_key)
            if op == "==":
                return _typed_equal(left, right, candidate_key)
            if op == "!=":
                return not _typed_equal(left, right, candidate_key)
            return _typed_order(op, left, right, candidate_key)
        raise UsesResolutionInputError(
            message=f"unknown predicate expression operator {op!r}",
            details={"op": op, "candidate": candidate_key},
        )
    raise UsesResolutionInputError(
        message=(
            f"predicate operand must be literal/reference/expression, "
            f"got {operand_type!r}"
        ),
        details={"operand_type": operand_type, "candidate": candidate_key},
    )


# ---------------------------------------------------------------------------
# Resolution
# ---------------------------------------------------------------------------
def resolve_uses_dependency(hub: Any, dep: Any) -> tuple[dict[str, Any], UsesResolutionRecord]:
    """Resolve one predicate-filtered/policy-carried uses dependency.

    Returns ``(payload, record)`` for the single surviving candidate. Raises
    a typed :class:`UsesResolutionError` subclass otherwise:

    - zero candidates at any stage → :class:`UsesCandidateNotFoundError`
    - multiple survivors → :class:`UsesAmbiguousCandidateError` (even with a
      carried policy — carriage is not execution)
    - predicate type violations → :class:`UsesPredicateTypeError`
    - missing candidate attributes → :class:`UsesMissingAttributeError`
    - malformed inputs → :class:`UsesResolutionInputError`
    """
    dep_type = getattr(dep, "dependency_type", None) or getattr(dep, "kind", None)
    name = getattr(dep, "name", "")
    version = getattr(dep, "version", "")
    alias = getattr(dep, "alias", "")
    predicate = getattr(dep, "predicate", None)
    select_policy = getattr(dep, "select_policy", None)

    if predicate is None and select_policy is None:
        raise UsesResolutionInputError(
            message=(
                "resolve_uses_dependency requires a predicate or selection "
                "policy; classic uses entries keep the direct typed accessors"
            ),
            details={"dependency_type": dep_type, "name": name, "version": version},
        )
    _validate_policy_carriage(select_policy)

    category, accessor = _registry_accessor(hub, dep_type)

    try:
        registry = hub.get_registry(category)
        listed = sorted(str(key) for key in registry.list())
    except Exception as exc:
        raise UsesResolutionInputError(
            message=f"registry category '{category}' is not available for uses resolution",
            details={"category": category},
            underlying=exc,
        ) from exc

    name_matches = [key for key in listed if _split_registry_key(key)[0] == name]
    equivalents = set(_version_equivalents_for(version))
    version_matches = [key for key in name_matches if _split_registry_key(key)[1] in equivalents]

    if not version_matches:
        if not listed:
            stage = "discovery"
        elif not name_matches:
            stage = "name"
        else:
            stage = "version"
        raise UsesCandidateNotFoundError(
            message=(
                f"no {category} candidate matches '{name}@{version}' for uses "
                f"entry '{alias}' (stage: {stage})"
            ),
            details={
                "stage": stage,
                "dependency_type": dep_type,
                "name": name,
                "version": version,
                "alias": alias,
                "version_equivalents": sorted(equivalents),
                "candidates_considered": listed,
                "name_matches": name_matches,
                "select_policy": select_policy,
            },
        )

    payloads: dict[str, dict[str, Any]] = {}
    for key in version_matches:
        try:
            payloads[key] = accessor(key)
        except Exception as exc:
            raise UsesResolutionInputError(
                message=(
                    f"candidate '{key}' was listed by the {category} registry "
                    "but is not retrievable through the typed accessor"
                ),
                details={"category": category, "candidate": key},
                underlying=exc,
            ) from exc

    if predicate is not None:
        # Single deterministic verdict pass: a predicate whose value is not
        # Boolean (e.g. a bare non-Boolean literal or a string attribute
        # reference used bare) is a typed condition error, never truthiness.
        verdicts: dict[str, bool] = {}
        for key in version_matches:
            verdict = evaluate_uses_predicate(predicate, payloads[key], candidate_key=key)
            if not isinstance(verdict, bool):
                raise UsesPredicateTypeError(
                    message=(
                        f"uses predicate must evaluate to a Boolean; got "
                        f"{_type_category(verdict)}"
                    ),
                    details={
                        "candidate": key,
                        "dependency_type": dep_type,
                        "alias": alias,
                    },
                )
            verdicts[key] = verdict
        matching = [key for key in version_matches if verdicts[key]]
        basis = "unique_predicate_match"
    else:
        # Policy-only carriage: the candidate set is the version-match set.
        # The policy does NOT narrow it further — execution is D3-deferred.
        matching = list(version_matches)
        basis = "unique_version_match"

    if len(matching) > 1:
        raise UsesAmbiguousCandidateError(
            message=(
                f"uses entry '{alias}' ({name}@{version}) matched "
                f"{len(matching)} candidates {matching}; ambiguous selection "
                "is never silently resolved and carried selection policies do "
                "not execute at D2-L2"
            ),
            details={
                "dependency_type": dep_type,
                "name": name,
                "version": version,
                "alias": alias,
                "matching_candidates": matching,
                "select_policy": select_policy,
                "resolution_basis": basis,
            },
        )
    if not matching:
        raise UsesCandidateNotFoundError(
            message=(
                f"uses entry '{alias}' ({name}@{version}) matched "
                f"{len(version_matches)} version candidates but the predicate "
                "eliminated every one; no silent first-match is permitted"
            ),
            details={
                "stage": "predicate",
                "dependency_type": dep_type,
                "name": name,
                "version": version,
                "alias": alias,
                "version_matches": version_matches,
                "select_policy": select_policy,
            },
        )

    resolved_key = matching[0]
    record = UsesResolutionRecord(
        dependency_type=str(dep_type),
        name=str(name),
        version=str(version),
        alias=str(alias),
        category=category,
        candidates_considered=tuple(listed),
        name_matches=tuple(name_matches),
        version_matches=tuple(version_matches),
        matching_candidates=tuple(matching),
        resolved_key=resolved_key,
        resolution_basis=basis,
        select_policy=select_policy,
        predicate=dict(predicate) if isinstance(predicate, Mapping) else None,
    )
    return payloads[resolved_key], record
