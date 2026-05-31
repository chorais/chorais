from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Protocol, TypedDict

from .executable_plan import PredicateIR
from .memory_adapter import MemoryAdapterProtocol
from .runtime_classes import (
    CanonicalError,
    PersonaRuntimeContext,
    RuntimeState,
    to_canonical_dict,
)


class PredicateEvaluationResult(TypedDict, total=False):
    value: bool
    details: dict[str, Any]
    error: CanonicalError


class PredicateEvaluatorProtocol(Protocol):
    def evaluate(
        self,
        predicate_ir: PredicateIR,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> PredicateEvaluationResult:
        ...


@dataclass(slots=True)
class DefaultPredicateEvaluator:
    memory_adapter: MemoryAdapterProtocol
    debug_callback: Callable[[dict[str, Any]], None] | None = None

    def set_debug_callback(self, callback: Callable[[dict[str, Any]], None] | None) -> None:
        self.debug_callback = callback

    def evaluate(
        self,
        predicate_ir: PredicateIR,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> PredicateEvaluationResult:
        try:
            if predicate_ir.kind == "always":
                result = {"value": True, "details": {"kind": "always"}}
                self._emit_debug(predicate_ir=predicate_ir, stage_id=stage_id, result=result)
                return result
            if predicate_ir.kind == "never":
                result = {"value": False, "details": {"kind": "never"}}
                self._emit_debug(predicate_ir=predicate_ir, stage_id=stage_id, result=result)
                return result
            if predicate_ir.kind == "error":
                result = {"value": False, "details": {"kind": "error"}}
                self._emit_debug(predicate_ir=predicate_ir, stage_id=stage_id, result=result)
                return result

            node = self._normalise_expression_node(predicate_ir)
            if node is None:
                raise ValueError("conditional predicate requires a structured IR expression node")

            evaluated = self._evaluate_node(
                node=node,
                context=context,
                state=state,
                stage_id=stage_id,
            )
            result = {
                "value": bool(evaluated),
                "details": {
                    "kind": "conditional",
                    "expression_type": self._expression_type(node),
                    "evaluated_value": self._serializable_value(evaluated),
                },
            }
            self._emit_debug(predicate_ir=predicate_ir, stage_id=stage_id, result=result)
            return result
        except Exception as exc:
            node = self._normalise_expression_node(predicate_ir)
            error = self._canonical_error(
                stage_id=stage_id,
                message=str(exc) or exc.__class__.__name__,
                ir_node=node if isinstance(node, Mapping) else None,
            )
            result = {
                "value": False,
                "details": {
                    "kind": str(predicate_ir.kind),
                    "error": str(error["code"]),
                },
                "error": error,
            }
            self._emit_debug(predicate_ir=predicate_ir, stage_id=stage_id, result=result)
            return result

    def _emit_debug(self, *, predicate_ir: PredicateIR, stage_id: str, result: PredicateEvaluationResult) -> None:
        if self.debug_callback is None:
            return
        expression = predicate_ir.expression if isinstance(predicate_ir.expression, Mapping) else {"value": predicate_ir.expression}
        canonical_expression = to_canonical_dict({"value": expression})["value"]
        predicate_id = f"{predicate_ir.kind}:{json.dumps(canonical_expression, sort_keys=True, separators=(',', ':'))}"
        payload = {
            "stage_id": stage_id,
            "predicate_id": predicate_id,
            "input": {
                "kind": str(predicate_ir.kind),
                "expression": canonical_expression,
            },
            "output": bool(result.get("value", False)),
            "diagnostics": to_canonical_dict({"value": dict(result.get("details", {}))})["value"],
        }
        try:
            self.debug_callback(payload)
        except Exception:
            return

    def _normalise_expression_node(self, predicate_ir: PredicateIR) -> Mapping[str, Any] | None:
        expression = predicate_ir.expression
        if isinstance(expression, Mapping):
            return expression
        if isinstance(predicate_ir.raw, Mapping):
            return predicate_ir.raw
        return None

    def _evaluate_node(
        self,
        *,
        node: Mapping[str, Any],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> Any:
        if "value" in node:
            return node["value"]

        if "var" in node:
            path = str(node["var"])
            return self._resolve_var(path=path, context=context, state=state)

        if "memory_read" in node:
            payload = node["memory_read"]
            if not isinstance(payload, Mapping):
                raise ValueError("memory_read node payload must be an object")
            scope = str(payload.get("scope") or "")
            key = str(payload.get("key") or "")
            if not scope:
                raise ValueError("memory_read.scope is required")
            try:
                result = self.memory_adapter.read(
                    scope,
                    {"key": key},
                    context=context,
                    state=state,
                    stage_id=stage_id,
                )
            except TypeError:
                result = self.memory_adapter.read(scope, {"key": key}, context)

            if hasattr(result, "success") and hasattr(result, "canonical_errors"):
                if not bool(getattr(result, "success")):
                    canonical_errors = tuple(getattr(result, "canonical_errors") or ())
                    if canonical_errors:
                        raise ValueError(str(canonical_errors[0].get("message") or canonical_errors[0].get("code")))
                    raise ValueError("memory_read failed")
                return getattr(result, "value", None)

            records = [dict(record) for record in result.records]
            if records and isinstance(records[0], Mapping) and "value" in records[0]:
                return records[0]["value"]
            return records

        op = str(node.get("op") or "")
        if not op:
            raise ValueError("IR node must contain one of: value, var, memory_read, op")

        if op == "not":
            arg = self._require_mapping(node, "arg")
            return not bool(self._evaluate_node(node=arg, context=context, state=state, stage_id=stage_id))

        if op in ("and", "or"):
            args_raw = node.get("args")
            if not isinstance(args_raw, list) or not args_raw:
                raise ValueError(f"{op} operator requires non-empty args array")
            args = [self._as_mapping(item, field="args") for item in args_raw]
            if op == "and":
                return all(bool(self._evaluate_node(node=item, context=context, state=state, stage_id=stage_id)) for item in args)
            return any(bool(self._evaluate_node(node=item, context=context, state=state, stage_id=stage_id)) for item in args)

        if op in ("eq", "neq", "gt", "lt", "gte", "lte"):
            left_node = self._require_mapping(node, "left")
            right_node = self._require_mapping(node, "right")
            left = self._evaluate_node(node=left_node, context=context, state=state, stage_id=stage_id)
            right = self._evaluate_node(node=right_node, context=context, state=state, stage_id=stage_id)
            return self._compare(op=op, left=left, right=right)

        raise ValueError(f"unsupported predicate operator: {op!r}")

    def _resolve_var(
        self,
        *,
        path: str,
        context: PersonaRuntimeContext,
        state: RuntimeState,
    ) -> Any:
        if not path:
            raise KeyError("variable path cannot be empty")
        segments = path.split(".")
        root = segments[0]
        tail = segments[1:]

        if root == "stage_locals":
            return self._walk_path(state.stage_locals, tail)

        if root == "accumulated_outputs":
            return self._walk_path(state.accumulated_outputs, tail)

        if root == "context":
            if not tail:
                return context.to_canonical_dict()
            attr = tail[0]
            if not hasattr(context, attr):
                raise KeyError(f"unknown context attribute {attr!r}")
            current: Any = getattr(context, attr)
            return self._walk_path(current, tail[1:])

        raise KeyError(f"unsupported variable root {root!r}")

    def _walk_path(self, current: Any, segments: list[str]) -> Any:
        for segment in segments:
            if isinstance(current, Mapping):
                if segment not in current:
                    raise KeyError(f"missing key {segment!r}")
                current = current[segment]
                continue
            if isinstance(current, tuple):
                index = int(segment)
                current = current[index]
                continue
            raise KeyError(f"cannot resolve path segment {segment!r}")
        return current

    def _compare(self, *, op: str, left: Any, right: Any) -> bool:
        if op == "eq":
            return left == right
        if op == "neq":
            return left != right

        numeric_left = self._as_number(left)
        numeric_right = self._as_number(right)
        if op == "gt":
            return numeric_left > numeric_right
        if op == "lt":
            return numeric_left < numeric_right
        if op == "gte":
            return numeric_left >= numeric_right
        if op == "lte":
            return numeric_left <= numeric_right
        raise ValueError(f"unsupported comparison operator {op!r}")

    def _as_number(self, value: Any) -> float:
        if isinstance(value, bool):
            raise TypeError("boolean values cannot be used in numeric comparisons")
        if isinstance(value, (int, float)):
            return float(value)
        raise TypeError(f"value {value!r} is not numeric")

    def _require_mapping(self, node: Mapping[str, Any], field: str) -> Mapping[str, Any]:
        if field not in node:
            raise ValueError(f"operator node missing required field {field!r}")
        return self._as_mapping(node[field], field=field)

    def _as_mapping(self, value: Any, *, field: str) -> Mapping[str, Any]:
        if isinstance(value, Mapping):
            return value
        raise ValueError(f"field {field!r} must be an object")

    def _canonical_error(
        self,
        *,
        stage_id: str,
        message: str,
        ir_node: Mapping[str, Any] | None,
    ) -> CanonicalError:
        metadata: dict[str, Any] = {"stage_id": stage_id}
        if ir_node is not None:
            metadata["ir_node"] = dict(ir_node)
        return {
            "severity": "error",
            "code": "runtime.router.predicate_evaluation_error",
            "origin": "predicate_evaluator",
            "message": message,
            "metadata": to_canonical_dict({"value": metadata})["value"],
        }

    def _expression_type(self, node: Mapping[str, Any]) -> str:
        if "op" in node:
            return str(node["op"])
        if "var" in node:
            return "var"
        if "value" in node:
            return "value"
        if "memory_read" in node:
            return "memory_read"
        return "unknown"

    def _serializable_value(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            return to_canonical_dict({"value": value})["value"]
        if isinstance(value, tuple):
            return [self._serializable_value(item) for item in value]
        if isinstance(value, list):
            return [self._serializable_value(item) for item in value]
        return value


__all__ = [
    "DefaultPredicateEvaluator",
    "PredicateEvaluationResult",
    "PredicateEvaluatorProtocol",
]
