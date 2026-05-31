"""Error helper factories for scena validation passes (X.5.1.8).

Provides consistent ScenaValidationError construction for all passes
(X.5.1.1–X.5.1.7). Using these helpers ensures uniform error codes,
message formatting, and path attachment across the entire validation layer.

NOTE: This module is distinct from chorais/scena/errors.py. That module
defines the ScenaValidationError *dataclass*. This module defines *factory
functions* that construct instances of it.

Standard error codes:
    X5-VAL-001  missing required field
    X5-VAL-002  invalid type
    X5-VAL-003  invalid enum value
    X5-VAL-004  invalid identifier
    X5-VAL-010  generic field error
    X5-REF-001  unresolved stage reference      (used by resolvers.py)
    X5-REF-002  unresolved transition reference (used by resolvers.py)
    X5-REF-003  unresolved schema reference     (used by resolvers.py)
"""

from __future__ import annotations

from typing import Any, Literal

from chorais.scena.errors import ErrorOrigin, ScenaValidationError

ScenaErrorSeverity = Literal["error", "warning", "info"]


def _default_fix_for_code(code: str) -> str:
    upper = code.upper()
    if "MISSING" in upper:
        return "Add the missing required value."
    if "UNKNOWN" in upper:
        return "Use a known value or register the referenced item."
    if "TYPE_MISMATCH" in upper or "INVALID_TYPE" in upper:
        return "Provide a value with the expected type."
    if "INVALID_FORMAT" in upper or "INVALID" in upper:
        return "Correct the value to match the required format."
    if "CONSTRAINT" in upper:
        return "Adjust the declared constraints to match the scena version."
    if "INCOMPATIBLE" in upper:
        return "Align the scena version and compatibility metadata with engine support."
    if "DEPRECATED" in upper:
        return "Upgrade to a supported, non-deprecated version or feature."
    if "CONFLICT" in upper:
        return "Resolve the conflicting values and keep one canonical definition."
    if "ORDERING" in upper:
        return "Normalize declaration order to deterministic canonical ordering."
    return "Review this field and update it to satisfy validation rules."


def error(
    code: str,
    message: str,
    *,
    ast_path: tuple[str, ...] | None = None,
    semantic_path: str | None = None,
    fix: str | None = None,
    severity: ScenaErrorSeverity = "error",
) -> ScenaValidationError:
    """Create a ScenaValidationError with the given fields.

    This is the primary factory. Use more specific helpers when applicable
    (error_for_missing, error_for_invalid_type, etc.) for consistent usage.

    Args:
        code: Machine-readable error code (e.g. "X5-VAL-001").
        message: Human-readable description.
        ast_path: Optional tuple of AST path components.
        semantic_path: Optional dot-separated semantic location string.
        fix: Optional suggested remediation message.
        severity: "error" | "warning" | "info". Defaults to "error".

    Returns:
        A new ScenaValidationError instance.
    """
    suggested_fix = fix if fix is not None else _default_fix_for_code(code)
    return ScenaValidationError(
        code=code,
        message=message,
        severity=severity,
        ast_path=ast_path or (),
        semantic_path=semantic_path,
        suggested_fix=suggested_fix,
    )


def error_for_field(
    field: str,
    message: str,
    *,
    ast_path: tuple[str, ...] | None = None,
    code: str = "X5-VAL-010",
    severity: ScenaErrorSeverity = "error",
) -> ScenaValidationError:
    """Create a validation error for a specific named field.

    Args:
        field: The field name that triggered the error.
        message: Human-readable description of the problem.
        ast_path: Optional AST location path.
        code: Error code. Defaults to X5-VAL-010.
        severity: Severity level. Defaults to "error".

    Returns:
        ScenaValidationError referencing the field.
    """
    return ScenaValidationError(
        code=code,
        message=f"Field '{field}': {message}",
        severity=severity,
        ast_path=ast_path or (),
    )


def error_for_missing(
    field: str,
    *,
    ast_path: tuple[str, ...] | None = None,
) -> ScenaValidationError:
    """Create a "missing required field" error.

    Standard code: X5-VAL-001.

    Args:
        field: The name of the missing field.
        ast_path: Optional AST location path.

    Returns:
        ScenaValidationError with code X5-VAL-001.
    """
    return ScenaValidationError(
        code="X5-VAL-001",
        message=f"Missing required field: '{field}'",
        severity="error",
        ast_path=ast_path or (),
        suggested_fix=f"Add the required field '{field}'",
    )


def error_for_invalid_type(
    field: str,
    expected: str,
    actual: Any,
    *,
    ast_path: tuple[str, ...] | None = None,
) -> ScenaValidationError:
    """Create an "invalid type" error for a field.

    Standard code: X5-VAL-002.

    Args:
        field: The field with an unexpected type.
        expected: Expected type description (e.g. "string", "number").
        actual: The actual value (its Python type name is reported).
        ast_path: Optional AST location path.

    Returns:
        ScenaValidationError with code X5-VAL-002.
    """
    actual_type = type(actual).__name__
    return ScenaValidationError(
        code="X5-VAL-002",
        message=f"Field '{field}': expected {expected}, got {actual_type}",
        severity="error",
        ast_path=ast_path or (),
        suggested_fix=f"Change '{field}' to a {expected} value",
    )


def error_for_invalid_enum(
    field: str,
    actual: Any,
    allowed: list[Any],
    *,
    ast_path: tuple[str, ...] | None = None,
) -> ScenaValidationError:
    """Create an "invalid enum value" error for a field.

    Standard code: X5-VAL-003.

    Args:
        field: The field with an unexpected enum value.
        actual: The invalid value that was provided.
        allowed: Complete list of accepted values.
        ast_path: Optional AST location path.

    Returns:
        ScenaValidationError with code X5-VAL-003.
    """
    allowed_str = ", ".join(repr(v) for v in allowed)
    return ScenaValidationError(
        code="X5-VAL-003",
        message=f"Field '{field}': invalid value {actual!r}; must be one of [{allowed_str}]",
        severity="error",
        ast_path=ast_path or (),
        suggested_fix=f"Set '{field}' to one of: {allowed_str}",
    )


def attach_origin(
    err: ScenaValidationError,
    origin: ErrorOrigin,
) -> ScenaValidationError:
    """Return a new error with an ErrorOrigin attached.

    Enables provenance tracking as errors propagate through semantic passes.

    Args:
        err: The original ScenaValidationError.
        origin: The ErrorOrigin to attach.

    Returns:
        New ScenaValidationError with origin set, all other fields preserved.
    """
    return ScenaValidationError(
        code=err.code,
        message=err.message,
        severity=err.severity,
        ast_path=err.ast_path,
        semantic_path=err.semantic_path,
        origin=origin,
        suggested_fix=err.suggested_fix,
    )


__all__ = [
    "error",
    "error_for_field",
    "error_for_missing",
    "error_for_invalid_type",
    "error_for_invalid_enum",
    "attach_origin",
]
