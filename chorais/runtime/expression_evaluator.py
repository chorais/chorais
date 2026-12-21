"""WS6-D D2-L3 (COMMISSION-02 §8, IMP-04/IMP-05/LANG-D11): typed scalar
expression evaluation and immutable lexical binding scopes.

Design contracts honoured here (COMMISSION-02 §5/§8):

- Single resolution system: reference operands resolve either against the
  immutable lexical scope chain or — for WS-3 root paths — through the
  caller-supplied ``resolve_reference`` callback, which the stage executor
  binds to the existing WS-3 marker contract (``_ws3a_resolve_authored_value``).
  No second reference resolver exists.
- Typed dispatch: equality and ordering reuse the accepted D2-L2 numeric
  oracle (``chorais/runtime/uses_resolution.py::_typed_equal`` /
  ``_typed_order``) so ``3 == 3.0`` is true, ``-0.0 == 0.0`` is true and
  cross-category comparisons (including Python's ``True == 1``) are explicit
  typed errors — never implicit coercion.
- No truthiness: Boolean operators accept Boolean operands only; all operands
  of a fold expression are evaluated (no short-circuit) so operand type errors
  always surface deterministically, matching the L2 predicate contract.
- Immutability: :class:`LexicalScope` binds each name at most once; nested
  scopes shadow outer bindings through the parent chain without mutating them.
- Determinism: evaluation is side-effect free and deterministic; replay
  reconstructs bindings from journalled evidence without provider rediscovery.

Error model: every violation raises :class:`ExpressionEvaluationError` with a
machine-readable ``code``; the stage executor converts these into canonical
errors (``origin="stage_executor"``). No violation escapes as an unclassified
exception.
"""

from __future__ import annotations

import math
from typing import Any, Callable, Mapping

from .uses_resolution import (
    UsesPredicateTypeError,
    _is_chord_number,
    _typed_equal,
    _typed_order,
    _type_category,
)


class ExpressionEvaluationError(Exception):
    """Typed, machine-readable expression/binding evaluation failure."""

    def __init__(self, *, code: str, message: str, details: Mapping[str, Any] | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details: dict[str, Any] = dict(details or {})


class LexicalScope:
    """One immutable lexical scope in the D2-L3 binding chain.

    ``bind`` creates a binding at most once per scope (duplicate names are
    typed errors). ``resolve`` walks the parent chain, so a child scope
    shadows outer bindings read-only — an outer binding is never modified
    through a nested scope. Sibling scopes are isolated: a private binding in
    one sibling is invisible to the other.
    """

    def __init__(self, *, scope_id: str, scope_kind: str, parent: "LexicalScope | None" = None) -> None:
        if parent is not None and not isinstance(parent, LexicalScope):
            raise TypeError("LexicalScope parent must be a LexicalScope or None")
        self.scope_id = scope_id
        self.scope_kind = scope_kind
        self.parent = parent
        self._bindings: dict[str, Any] = {}
        self._order: list[str] = []

    def bind(self, name: str, value: Any) -> None:
        key = str(name).strip()
        if not key:
            raise ExpressionEvaluationError(
                code="binding.name_empty",
                message="a lexical binding requires a non-empty name",
            )
        if key in self._bindings:
            raise ExpressionEvaluationError(
                code="binding.duplicate",
                message=(
                    f"lexical binding '{key}' is declared more than once in "
                    "the same lexical scope; bindings are immutable and "
                    "unique per scope (F-L3-30)"
                ),
                details={"binding": key, "scope_id": self.scope_id},
            )
        self._bindings[key] = value
        self._order.append(key)

    def has(self, name: str) -> bool:
        key = str(name).strip()
        scope: LexicalScope | None = self
        while scope is not None:
            if key in scope._bindings:
                return True
            scope = scope.parent
        return False

    def resolve(self, name: str) -> Any:
        key = str(name).strip()
        scope: LexicalScope | None = self
        while scope is not None:
            if key in scope._bindings:
                return scope._bindings[key]
            scope = scope.parent
        raise ExpressionEvaluationError(
            code="binding.missing",
            message=(
                f"lexical binding '{key}' is not declared in any visible "
                "lexical scope (F-L3-37)"
            ),
            details={"binding": key, "scope_id": self.scope_id},
        )

    def names(self) -> tuple[str, ...]:
        return tuple(self._order)

    def declared_value(self, name: str) -> Any:
        """Return a binding declared in THIS scope only (no parent walk)."""
        return self._bindings.get(str(name).strip())

    def child(self, *, scope_id: str, scope_kind: str) -> "LexicalScope":
        return LexicalScope(scope_id=scope_id, scope_kind=scope_kind, parent=self)


_BINDING_LITERAL_VALUE_TYPES = frozenset({"integer", "number", "string", "boolean", "null"})

_COMPARISON_OPS = frozenset({"==", "!=", "<", "<=", ">", ">="})
_FOLD_OPS = frozenset({"and", "or"})


def _evaluate_literal(operand: Mapping[str, Any]) -> Any:
    value_type = operand.get("value_type")
    value = operand.get("value")
    if value_type == "null":
        if "value" not in operand or value is not None:
            raise ExpressionEvaluationError(
                code="expression.literal_shape",
                message="null literal operand carries a non-null value",
                details={"value_type": value_type, "value": value},
            )
        return None
    if value_type == "boolean":
        if not isinstance(value, bool):
            raise ExpressionEvaluationError(
                code="expression.literal_shape",
                message="boolean literal operand carries a non-boolean value",
                details={"value_type": value_type, "value": value},
            )
        return value
    if value_type == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            raise ExpressionEvaluationError(
                code="expression.literal_shape",
                message="integer literal operand carries a non-integer value",
                details={"value_type": value_type, "value": value},
            )
        return value
    if value_type == "number":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ExpressionEvaluationError(
                code="expression.literal_shape",
                message="numeric literal operand carries a non-numeric value",
                details={"value_type": value_type, "value": value},
            )
        if not math.isfinite(float(value)):
            raise ExpressionEvaluationError(
                code="expression.literal_not_finite",
                message=(
                    "non-finite numeric values are rejected (finite-number "
                    "validation, IMP-09); Chord accepts no NaN, infinity or "
                    "out-of-range numeric value"
                ),
                details={"value_type": value_type, "value": value},
            )
        return value
    if value_type == "string":
        if not isinstance(value, str):
            raise ExpressionEvaluationError(
                code="expression.literal_shape",
                message="string literal operand carries a non-string value",
                details={"value_type": value_type, "value": value},
            )
        return value
    raise ExpressionEvaluationError(
        code="expression.literal_shape",
        message=f"unknown literal value_type {value_type!r}",
        details={"value_type": value_type, "value": value},
    )


def _walk_typed_value(value: Any, segments: list[str]) -> Any:
    """Walk remaining reference segments over an already-resolved value.

    Used for lexical references deeper than their root binding
    (``b.field`` where ``b`` is a binding). Mappings walk by key; any other
    container or a missing key is a typed error — never ``None`` carriage.
    """
    node = value
    walked: list[str] = []
    for segment in segments:
        walked.append(segment)
        if not isinstance(node, Mapping) or segment not in node:
            raise ExpressionEvaluationError(
                code="binding.lexical_path_invalid",
                message=(
                    f"lexical reference segment '{segment}' does not resolve "
                    "on the bound value: lexical values are typed scalars at "
                    "D2-L3 and only mappings expose field segments"
                ),
                details={"resolved_prefix": walked[:-1], "segment": segment},
            )
        node = node[segment]
    return node


def _gate_computed_index_value(value: Any, *, operand_text: str) -> int:
    """Typed computed-index gate (WS-LE LE-M1, IDX01..IDX12).

    Bool-first: Python treats ``bool`` as an ``int`` subclass, so the boolean
    check MUST precede integer admissibility — ``true`` is NOT a valid index
    merely because Python treats ``True`` as integer-like (critical type
    rule, LE-M1 commission §3). No implicit coercion, no negative-index
    wraparound, no non-finite acceptance; every violation is an explicit
    typed :class:`ExpressionEvaluationError`, never a silent substitution.
    """
    if isinstance(value, bool):
        raise ExpressionEvaluationError(
            code="binding.index.boolean_rejected",
            message=(
                f"computed index '{operand_text}' evaluated to a Boolean; "
                "Boolean values are not valid indices (true is not an "
                "integer-like index in Chord)"
            ),
            details={"operand": operand_text, "value_type": "boolean"},
        )
    if isinstance(value, int):
        if value < 0:
            raise ExpressionEvaluationError(
                code="binding.index.negative_rejected",
                message=(
                    f"computed index '{operand_text}' evaluated to {value}; "
                    "negative indices are not authorised (no Python-style "
                    "wraparound)"
                ),
                details={"operand": operand_text, "value": value},
            )
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ExpressionEvaluationError(
                code="binding.index.non_finite_rejected",
                message=(
                    f"computed index '{operand_text}' evaluated to a "
                    "non-finite number; Chord rejects NaN, infinity and "
                    "out-of-range numeric values as indices"
                ),
                details={"operand": operand_text, "value_type": "number"},
            )
        raise ExpressionEvaluationError(
            code="binding.index.float_rejected",
            message=(
                f"computed index '{operand_text}' evaluated to the "
                f"non-integer number {value!r}; only non-negative integers "
                "are valid indices (no implicit float-to-integer conversion)",
            ),
            details={"operand": operand_text, "value_type": "number", "value": value},
        )
    if value is None:
        raise ExpressionEvaluationError(
            code="binding.index.null_rejected",
            message=(
                f"computed index '{operand_text}' evaluated to null; null is "
                "not a valid index"
            ),
            details={"operand": operand_text, "value_type": "null"},
        )
    if isinstance(value, str):
        raise ExpressionEvaluationError(
            code="binding.index.string_rejected",
            message=(
                f"computed index '{operand_text}' evaluated to a string; "
                "strings are not valid indices (no implicit conversion)"
            ),
            details={"operand": operand_text, "value_type": "string"},
        )
    raise ExpressionEvaluationError(
        code="binding.index.unsupported_expression",
        message=(
            f"computed index '{operand_text}' evaluated to a "
            f"{_type_category(value)} value; only non-negative integer "
            "values are valid indices"
        ),
        details={"operand": operand_text, "value_type": _type_category(value)},
    )


def _evaluate_reference(
    operand: Mapping[str, Any],
    *,
    scope: LexicalScope | None,
    resolve_reference: Callable[[list[str], list[str]], Any] | None,
) -> Any:
    # Payload carriage deep-freezes list-shaped operands into tuples
    # (ExecutableStage._freeze_value), so accepted sequence types are
    # (list, tuple) — never strings, which would silently index segment-wise.
    path = operand.get("path")
    if (
        not isinstance(path, (list, tuple))
        or not path
        or not all(isinstance(segment, str) and segment.strip() for segment in path)
    ):
        raise ExpressionEvaluationError(
            code="expression.reference_shape",
            message="reference operand must carry a non-empty path of non-empty string segments",
            details={"operand": dict(operand)},
        )
    kinds_raw = operand.get("segment_kinds")
    kinds = [str(kind) for kind in kinds_raw] if isinstance(kinds_raw, (list, tuple)) else []
    segments = [str(segment).strip() for segment in path]
    root = segments[0]

    # WS-LE LE-M1 computed-index pre-pass (GOLD03..GOLD09): evaluate every
    # computed-index operand left-to-right through the SAME single typed
    # expression machinery (recursive reuse, no second evaluator), apply the
    # typed non-negative-integer gate, then splice the canonical decimal
    # ordinal into the path as an ordinary literal 'index' segment so the
    # downstream resolution is byte-identical to accepted literal indexing.
    # Out-of-range, scalar-target and missing-collection failures ride the
    # existing canonical resolution errors (D06).
    if "computed_index" in kinds:
        index_operands_raw = operand.get("index_operands")
        if (
            not isinstance(index_operands_raw, (list, tuple))
            or len(index_operands_raw) != len(path)
        ):
            raise ExpressionEvaluationError(
                code="expression.reference_shape",
                message=(
                    "computed-index reference operand must carry index_operands "
                    "aligned 1:1 with its path segments"
                ),
                details={"operand": dict(operand)},
            )
        evaluated_segments: list[str] = []
        evaluated_kinds: list[str] = []
        for segment, kind, index_operand in zip(segments, kinds, index_operands_raw):
            if kind != "computed_index":
                evaluated_segments.append(segment)
                evaluated_kinds.append(kind)
                continue
            if index_operand is None:
                raise ExpressionEvaluationError(
                    code="expression.reference_shape",
                    message=(
                        f"computed-index segment '{segment}' carries no typed "
                        "index operand"
                    ),
                    details={"operand": dict(operand), "segment": segment},
                )
            value = evaluate_expression_operand(
                index_operand, scope=scope, resolve_reference=resolve_reference
            )
            ordinal = _gate_computed_index_value(value, operand_text=segment)
            evaluated_segments.append(str(ordinal))
            evaluated_kinds.append("index")
        segments = evaluated_segments
        kinds = evaluated_kinds
        root = segments[0]

    # Namespace separation (COMMISSION-02 §5.4): lexical names never shadow
    # WS-3 roots and WS-3 roots can never be lexical bindings (the builder
    # rejects such collisions), so checking the lexical scope first is
    # deterministic and never reinterprets a WS-3 reference.
    if scope is not None and scope.has(root):
        value = scope.resolve(root)
        if len(segments) > 1:
            return _walk_typed_value(value, segments[1:])
        return value
    if resolve_reference is None:
        raise ExpressionEvaluationError(
            code="binding.missing",
            message=(
                f"reference root '{root}' is neither a declared lexical "
                "binding nor resolvable without a reference resolver"
            ),
            details={"reference": ".".join(segments)},
        )
    return resolve_reference(segments, kinds)


def evaluate_expression_operand(
    operand: Any,
    *,
    scope: LexicalScope | None = None,
    resolve_reference: Callable[[list[str], list[str]], Any] | None = None,
) -> Any:
    """Evaluate one typed expression operand to its Chord value.

    Deterministic, side-effect free and typed end to end. Comparison and
    Boolean semantics reuse the accepted D2-L2 numeric oracle; all fold
    operands are evaluated (no short-circuit). Type violations raise
    :class:`ExpressionEvaluationError` with a machine-readable code.
    """
    if not isinstance(operand, Mapping):
        raise ExpressionEvaluationError(
            code="expression.operand_shape",
            message=f"expression operand must be a dict, got {type(operand).__name__}",
            details={"operand_type": type(operand).__name__},
        )
    operand_type = operand.get("type")
    if operand_type == "literal":
        return _evaluate_literal(operand)
    if operand_type == "reference":
        return _evaluate_reference(operand, scope=scope, resolve_reference=resolve_reference)
    if operand_type == "expression":
        op = operand.get("op")
        operands = operand.get("operands")
        if not isinstance(operands, (list, tuple)) or not operands:
            raise ExpressionEvaluationError(
                code="expression.operand_shape",
                message=f"expression operand {op!r} must carry a non-empty operand list",
                details={"op": op},
            )
        if op in _FOLD_OPS:
            values = [
                evaluate_expression_operand(child, scope=scope, resolve_reference=resolve_reference)
                for child in operands
            ]
            for value in values:
                if not isinstance(value, bool):
                    raise ExpressionEvaluationError(
                        code="expression.boolean_operand_type",
                        message=(
                            f"boolean operator '{op}' accepts Boolean operands "
                            f"only (no truthiness); got {_type_category(value)} "
                            "(F-L3-44)"
                        ),
                        details={"op": op, "operand_type": _type_category(value)},
                    )
            if op == "and":
                return all(values)
            return any(values)
        if op == "not":
            if len(operands) != 1:
                raise ExpressionEvaluationError(
                    code="expression.operator_arity",
                    message="boolean operator 'not' takes exactly one operand",
                    details={"op": op, "operand_count": len(operands)},
                )
            value = evaluate_expression_operand(
                operands[0], scope=scope, resolve_reference=resolve_reference
            )
            if not isinstance(value, bool):
                raise ExpressionEvaluationError(
                    code="expression.boolean_operand_type",
                    message=(
                        "boolean operator 'not' accepts a Boolean operand only "
                        f"(no truthiness); got {_type_category(value)}"
                    ),
                    details={"op": op, "operand_type": _type_category(value)},
                )
            return not value
        if op in _COMPARISON_OPS:
            if len(operands) != 2:
                raise ExpressionEvaluationError(
                    code="expression.operator_arity",
                    message=(
                        f"comparison operator '{op}' takes exactly two operands; "
                        "chained comparisons are not supported at D2-L3"
                    ),
                    details={"op": op, "operand_count": len(operands)},
                )
            left = evaluate_expression_operand(
                operands[0], scope=scope, resolve_reference=resolve_reference
            )
            right = evaluate_expression_operand(
                operands[1], scope=scope, resolve_reference=resolve_reference
            )
            try:
                if op == "==":
                    return _typed_equal(left, right, None)
                if op == "!=":
                    return not _typed_equal(left, right, None)
                return _typed_order(op, left, right, None)
            except UsesPredicateTypeError as exc:
                # Single numeric-oracle rule: the accepted L2 typed
                # comparison contract raises; the L3 evaluator re-raises the
                # SAME verdict under its own machine-readable code without
                # forking the semantics.
                raise ExpressionEvaluationError(
                    code="expression.typed_comparison_invalid",
                    message=str(exc),
                    details={
                        "op": op,
                        "left_type": _type_category(left),
                        "right_type": _type_category(right),
                        "oracle_details": dict(getattr(exc, "details", {}) or {}),
                    },
                ) from exc
        raise ExpressionEvaluationError(
            code="expression.unknown_operator",
            message=f"unknown expression operator {op!r}",
            details={"op": op},
        )
    raise ExpressionEvaluationError(
        code="expression.operand_shape",
        message=(
            "expression operand must be literal/reference/expression, "
            f"got {operand_type!r}"
        ),
        details={"operand_type": operand_type},
    )


def evaluate_binding_declaration(
    declaration: Mapping[str, Any],
    *,
    scope: LexicalScope,
    resolve_reference: Callable[[list[str], list[str]], Any] | None = None,
) -> tuple[str, Any]:
    """Evaluate one binding declaration against ``scope`` and bind it.

    Returns ``(name, value)``. Duplicate names, invalid operands, forward
    references (unresolvable names) and non-finite literals all raise
    :class:`ExpressionEvaluationError` — the scope is left unchanged on
    failure (the binding is created only after its value fully evaluates).
    """
    if not isinstance(declaration, Mapping):
        raise ExpressionEvaluationError(
            code="binding.decl_shape",
            message=(
                f"binding declaration must be a dict, got "
                f"{type(declaration).__name__}"
            ),
        )
    name = str(declaration.get("name") or "").strip()
    if not name:
        raise ExpressionEvaluationError(
            code="binding.name_empty",
            message="a lexical binding requires a non-empty name",
        )
    value = evaluate_expression_operand(
        declaration.get("value"),
        scope=scope,
        resolve_reference=resolve_reference,
    )
    scope.bind(name, value)
    return name, value


# Re-exported for runtime consumers needing the shared Chord type-category
# helper without importing the uses-resolution module directly.
chord_type_category = _type_category
is_chord_number = _is_chord_number
