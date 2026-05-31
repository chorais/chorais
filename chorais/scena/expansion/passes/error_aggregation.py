"""Expansion error aggregation pass for X.5.2.8."""

from __future__ import annotations

import re
from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
    has_explicit_severity_policy,
    resolve_severity,
)

_GROUP_ORDER = {
    "overlay": 0,
    "expansion": 1,
    "inheritance": 2,
    "metadata": 3,
    "cycle": 4,
    "determinism": 5,
    "other": 6,
}

_STAGE_RE = re.compile(r"^stages\[(\d+)\](?:\.(.*))?$")
_TRANSITION_RE = re.compile(r"^transitions\[(\d+)\](?:\.(.*))?$")
_OVERLAY_RE = re.compile(r"^overlays\[(\d+)\](?:\.(.*))?$")
_EXPANSION_RE = re.compile(r"^expansions\[(\d+)\](?:\.(.*))?$")


def _sort_nested(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {k: _sort_nested(value[k]) for k in sorted(value.keys(), key=lambda i: str(i))}
    if isinstance(value, list):
        return [_sort_nested(item) for item in value]
    if isinstance(value, tuple):
        return [_sort_nested(item) for item in value]
    return value


def _severity_rank(severity: str) -> int:
    return 0 if severity == "error" else 1


def _classify_category(code: str) -> str:
    if code.startswith("SCENA_OVERLAY_"):
        return "overlay"
    if code.startswith("SCENA_EXPANSION_CYCLE_") or code == "SCENA_INHERITANCE_CYCLE":
        return "cycle"
    if code.startswith("SCENA_EXPANSION_"):
        return "expansion"
    if code.startswith("SCENA_INHERITANCE_"):
        return "inheritance"
    if code.startswith("SCENA_METADATA_"):
        return "metadata"
    if code.startswith("SCENA_DETERMINISM_"):
        return "determinism"
    return "other"


def _normalize_tail(tail: str | None) -> str:
    if not tail:
        return ""
    return f".{tail}"


def _ast_to_semantic_path(ctx: ExpansionContext, ast_path: str | None) -> str:
    if not ast_path:
        return "scena"

    stage_match = _STAGE_RE.match(ast_path)
    if stage_match:
        index = int(stage_match.group(1))
        tail = _normalize_tail(stage_match.group(2))
        for stage in ctx.validated.stages:
            if stage.index == index:
                return f"stages.{stage.name}{tail}"

    transition_match = _TRANSITION_RE.match(ast_path)
    if transition_match:
        index = int(transition_match.group(1))
        tail = _normalize_tail(transition_match.group(2))
        for transition in ctx.validated.transitions:
            if transition.index == index:
                return f"transitions.{transition.from_}->{transition.to}{tail}"

    overlay_match = _OVERLAY_RE.match(ast_path)
    if overlay_match:
        index = int(overlay_match.group(1))
        tail = _normalize_tail(overlay_match.group(2))
        for overlay in ctx.validated.overlays:
            if overlay.index == index:
                return f"overlays.{overlay.name}{tail}"

    expansion_match = _EXPANSION_RE.match(ast_path)
    if expansion_match:
        index = int(expansion_match.group(1))
        tail = _normalize_tail(expansion_match.group(2))
        for expansion in ctx.validated.expansions:
            if expansion.index == index:
                return f"expansions.{expansion.name}{tail}"

    transformed = ast_path.replace("[", ".").replace("]", "").replace("..", ".").strip(".")
    if not transformed:
        return "scena"
    if transformed == "metadata":
        return "scena.metadata"
    if transformed.startswith("scena"):
        return transformed
    if transformed.startswith(("stages.", "transitions.", "overlays.", "expansions.")):
        return transformed
    return f"scena.{transformed}"


def _normalize_base_fields(
    err: ExpansionError,
    ctx: ExpansionContext,
) -> tuple[str, str, str, str | None, str, dict[str, Any]]:
    code = err.code or "SCENA_EXPANSION_UNKNOWN_ERROR"
    message = err.message or "Expansion error"
    semantic_path = err.semantic_path or _ast_to_semantic_path(ctx, err.ast_path)
    ast_path = err.ast_path
    details = _sort_nested(dict(err.details or {}))

    category = _classify_category(code)
    details["category"] = category
    details["group"] = category

    severity = resolve_severity(code)

    return severity, code, message, ast_path, semantic_path, details


def normalise_error(err: ExpansionError, ctx: ExpansionContext) -> ExpansionError:
    severity, code, message, ast_path, semantic_path, details = _normalize_base_fields(err, ctx)

    if isinstance(err, ExpansionCycleError):
        cycle_paths = tuple(sorted(str(path) for path in err.cycle_paths))
        return ExpansionCycleError(
            code=code,
            message=message,
            severity=severity,
            ast_path=ast_path,
            semantic_path=semantic_path,
            origin=err.origin,
            details=details,
            cycle_paths=cycle_paths,
        )
    if isinstance(err, ExpansionReferenceError):
        return ExpansionReferenceError(
            code=code,
            message=message,
            severity=severity,
            ast_path=ast_path,
            semantic_path=semantic_path,
            origin=err.origin,
            details=details,
            reference=err.reference,
        )
    if isinstance(err, ExpansionSchemaError):
        return ExpansionSchemaError(
            code=code,
            message=message,
            severity=severity,
            ast_path=ast_path,
            semantic_path=semantic_path,
            origin=err.origin,
            details=details,
            field=err.field,
        )
    if isinstance(err, ExpansionConflictError):
        return ExpansionConflictError(
            code=code,
            message=message,
            severity=severity,
            ast_path=ast_path,
            semantic_path=semantic_path,
            origin=err.origin,
            details=details,
            field=err.field,
            sources=tuple(err.sources),
        )
    if isinstance(err, ExpansionMetadataError):
        return ExpansionMetadataError(
            code=code,
            message=message,
            severity=severity,
            ast_path=ast_path,
            semantic_path=semantic_path,
            origin=err.origin,
            details=details,
            metadata_type=err.metadata_type,
        )
    return ExpansionError(
        code=code,
        message=message,
        severity=severity,
        ast_path=ast_path,
        semantic_path=semantic_path,
        origin=err.origin,
        details=details,
    )


def _error_sort_key(err: ExpansionError) -> tuple[int, int, str, str, str, str]:
    group = str(dict(err.details).get("group") or "other")
    return (
        _severity_rank(err.severity),
        _GROUP_ORDER.get(group, 99),
        err.semantic_path or "",
        err.ast_path or "",
        err.code,
        err.message,
    )


def _dedup_key(err: ExpansionError) -> tuple[str, str, str, str]:
    return (
        err.code,
        err.semantic_path or "",
        err.ast_path or "",
        repr(_sort_nested(dict(err.details))),
    )


class ExpansionErrorAggregationPass:
    name = "error_aggregation"

    def run(self, ctx: ExpansionContext) -> None:
        if not ctx.errors:
            ctx.errors = []
            return

        raw_errors: list[ExpansionError] = list(ctx.errors)
        for err in ctx.errors:
            if has_explicit_severity_policy(err.code):
                continue
            raw_errors.append(
                ExpansionError(
                    code="SCENA_SEVERITY_POLICY_MISSING",
                    message=(
                        f"Error code '{err.code}' has no explicit severity policy entry. "
                        "Add a matching prefix in SEVERITY_POLICY."
                    ),
                    severity="warning",
                    ast_path=err.ast_path,
                    semantic_path=err.semantic_path or _ast_to_semantic_path(ctx, err.ast_path),
                    origin="severity_policy",
                    details={"missing_code": err.code},
                )
            )

        normalized = [normalise_error(err, ctx) for err in raw_errors]
        normalized.sort(key=_error_sort_key)

        deduped: list[ExpansionError] = []
        seen: set[tuple[str, str, str, str]] = set()
        for err in normalized:
            key = _dedup_key(err)
            if key in seen:
                continue
            seen.add(key)
            deduped.append(err)

        ctx.errors = deduped


__all__ = ["ExpansionErrorAggregationPass", "normalise_error"]
