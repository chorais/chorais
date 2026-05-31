"""Type validators and deterministic ordering helpers for scena validation (X.5.1.8).

All functions are pure, stateless, and deterministic.
Used by every validation pass (X.5.1.1–X.5.1.7).
"""

from __future__ import annotations

import re
from typing import Any

from chorais.scena.errors import ScenaValidationError

_IDENTIFIER_RE = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")

_SEVERITY_ORDER: dict[str, int] = {"error": 0, "warning": 1, "info": 2}


# ── Type validators ────────────────────────────────────────────────────────


def is_string(value: Any) -> bool:
    """Return True if value is a str (not a subtype of bool)."""
    return isinstance(value, str)


def is_number(value: Any) -> bool:
    """Return True if value is an int or float, but NOT a bool.

    Python booleans are ints, but must not be treated as numbers in schema
    validation — use is_boolean() for boolean fields.
    """
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_boolean(value: Any) -> bool:
    """Return True if value is a bool."""
    return isinstance(value, bool)


def is_list_of(value: Any, type_: type) -> bool:
    """Return True if value is a list/tuple whose every element is of type_."""
    return isinstance(value, (list, tuple)) and all(
        isinstance(item, type_) for item in value
    )


def is_dict(value: Any) -> bool:
    """Return True if value is a dict."""
    return isinstance(value, dict)


def is_valid_identifier(name: Any) -> bool:
    """Return True if name is a valid scena identifier.

    A valid identifier is a non-empty string starting with a letter or
    underscore and containing only letters, digits, and underscores.
    Matches: ^[a-zA-Z_][a-zA-Z0-9_]*$
    """
    if not isinstance(name, str) or not name:
        return False
    return bool(_IDENTIFIER_RE.match(name))


# ── Ordering helpers ───────────────────────────────────────────────────────


def sort_dict_by_key(d: dict[str, Any]) -> dict[str, Any]:
    """Return a new dict with keys sorted lexicographically.

    Used to ensure deterministic JSON/dict serialisation across passes.
    """
    return dict(sorted(d.items()))


def sort_errors(errors: list[ScenaValidationError]) -> list[ScenaValidationError]:
    """Sort errors deterministically by severity → semantic_path → ast_path → code → message.

    This is the canonical error ordering used throughout the validation
    pipeline (and in ValidationEngine._build_validated_scena).
    """
    return sorted(
        errors,
        key=lambda e: (
            _SEVERITY_ORDER.get(e.severity, 99),
            e.semantic_path or "scena",
            ".".join(e.ast_path),
            e.code,
            e.message,
        ),
    )


def sort_stages(stages: list[Any]) -> list[Any]:
    """Sort stages deterministically by name."""
    return sorted(stages, key=lambda s: s.name)


def sort_transitions(transitions: list[Any]) -> list[Any]:
    """Sort transitions deterministically by (from_, to) pair."""
    return sorted(transitions, key=lambda t: (t.from_, t.to))


__all__ = [
    "is_string",
    "is_number",
    "is_boolean",
    "is_list_of",
    "is_dict",
    "is_valid_identifier",
    "sort_dict_by_key",
    "sort_errors",
    "sort_stages",
    "sort_transitions",
]
