"""X.5.1.6 Validation Error Aggregation & Mapping Pass.

Collects all previously emitted validation errors, normalizes structure,
applies severity rules, derives path mappings, groups related diagnostics, and
stores a deterministic final error set on the validation context.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.errors import ErrorOrigin, ScenaValidationError
from chorais.scena.validation.passes import ValidationPass
from chorais.scena.validation.paths import ast_path_for, semantic_path_for
from chorais.scena.validation.utils import sort_errors


def _semantic_from_ast(ast_path: tuple[str, ...]) -> str:
    if not ast_path:
        return "scena"
    return ".".join(ast_path)


def _ast_from_semantic(semantic_path: str | None) -> tuple[str, ...]:
    if not semantic_path:
        return ast_path_for("")[:1]
    parts = tuple(part for part in semantic_path.split(".") if part)
    if not parts:
        return ("scena",)
    if parts[0] != "scena":
        return ("scena", *parts)
    return parts


def _default_origin(err: ScenaValidationError, semantic_path: str) -> ErrorOrigin:
    parts = tuple(part for part in semantic_path.split(".") if part)
    source_name = parts[1] if len(parts) > 1 else "scena"
    return ErrorOrigin(source_type="validated", source_name=source_name, path=semantic_path)


def _normalize_severity(err: ScenaValidationError) -> str:
    code = err.code.upper()
    if "UNKNOWN_FIELD" in code:
        return "warning"
    if "DEPRECATED" in code:
        return "warning"
    if code == "SCENA_VERSION_MINOR_MISMATCH":
        return "info"
    if "MISSING_REQUIRED" in code or "REQUIRED_FIELD_MISSING" in code:
        return "error"
    return err.severity or "error"


def _category_for(err: ScenaValidationError, semantic_path: str) -> str:
    code = err.code.upper()
    if ".stages." in semantic_path or "STAGE" in code:
        return "stage"
    if ".transitions." in semantic_path or "TRANSITION" in code:
        return "transition"
    if ".overlays." in semantic_path or "OVERLAY" in code:
        return "overlay"
    if ".expansions." in semantic_path or "EXPANSION" in code:
        return "expansion"
    if ".version" in semantic_path or "VERSION" in code:
        return "version"
    if ".metadata" in semantic_path or "METADATA" in code:
        return "metadata"
    return "scena"


def _normalize_error(err: ScenaValidationError) -> ScenaValidationError:
    ast_path = err.ast_path or ()
    semantic_path = err.semantic_path or None

    if ast_path and semantic_path is None:
        semantic_path = _semantic_from_ast(ast_path)
    elif semantic_path and not ast_path:
        ast_path = _ast_from_semantic(semantic_path)
    elif not ast_path and not semantic_path:
        ast_path = ("scena",)
        semantic_path = "scena"

    severity = _normalize_severity(err)
    origin = err.origin or _default_origin(err, semantic_path or "scena")
    fix = err.suggested_fix
    if fix is None and severity == "warning":
        fix = "Review the referenced field or declaration for compatibility."

    return ScenaValidationError(
        code=err.code,
        message=err.message,
        severity=severity,
        ast_path=ast_path,
        semantic_path=semantic_path,
        origin=origin,
        suggested_fix=fix,
    )


class ErrorAggregationPass(ValidationPass):
    """Normalize, group, and deterministically order validation errors."""

    name = "error_aggregation"

    def run(self, ctx: Any) -> None:
        normalized = [_normalize_error(err) for err in ctx.errors]
        sorted_errors = tuple(sort_errors(normalized))

        grouped: dict[tuple[str, str, str], list[ScenaValidationError]] = {}
        for err in sorted_errors:
            semantic_path = err.semantic_path or "scena"
            group_key = (_category_for(err, semantic_path), semantic_path, err.code)
            grouped.setdefault(group_key, []).append(err)

        ctx.errors = list(sorted_errors)
        ctx.aggregated_errors = sorted_errors
        ctx.grouped_errors = {
            key: tuple(grouped[key])
            for key in sorted(grouped, key=lambda item: (item[0], item[1], item[2]))
        }


__all__ = ["ErrorAggregationPass"]
