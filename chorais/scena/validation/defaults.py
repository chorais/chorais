"""Default value resolution utilities for scena validation (X.5.1.8).

All three functions are *non-destructive*: existing values in the config
are never overwritten. Defaults are applied only when a field is absent.
"""

from __future__ import annotations

from typing import Any


def apply_defaults(
    config: dict[str, Any],
    schema_defaults: dict[str, Any],
) -> dict[str, Any]:
    """Return a new config dict with schema defaults applied for missing fields.

    Non-destructive: existing config values are preserved. Only fields absent
    in *config* are populated from *schema_defaults*.

    Args:
        config: The original config dict.
        schema_defaults: Mapping of field name → default value.

    Returns:
        New dict with defaults applied. The original is not modified.
    """
    result = dict(config)
    for key, default_value in schema_defaults.items():
        if key not in result:
            result[key] = default_value
    return result


def merge_defaults(
    config: dict[str, Any],
    inherited_defaults: dict[str, Any],
) -> dict[str, Any]:
    """Merge inherited defaults into config, giving config values precedence.

    Semantically equivalent to ``apply_defaults`` but uses an explicit merge
    strategy suited for overlay/expansion default-inheritance chains where the
    final config should shadow all ancestor defaults.

    Args:
        config: The original config dict (higher precedence).
        inherited_defaults: Defaults from parent/inherited scope (lower precedence).

    Returns:
        New dict with inherited defaults providing only the missing fields.
        The original dicts are not modified.
    """
    result = dict(inherited_defaults)
    result.update(config)  # config keys always win
    return result


def resolve_missing_fields(
    config: dict[str, Any],
    schema: dict[str, Any],
) -> dict[str, Any]:
    """Resolve default values declared in a schema for fields absent in config.

    Reads default values from ``schema["defaults"]`` (if present) and
    applies them to any fields absent in *config*. Required fields that have
    no defaults remain absent; they will be caught by schema validation.

    Args:
        config: The original config dict.
        schema: Schema definition dict (may contain a ``"defaults"`` key).

    Returns:
        New dict with schema-declared defaults applied. The original is not
        modified.
    """
    schema_defaults: dict[str, Any] = schema.get("defaults", {})
    return apply_defaults(config, schema_defaults)


__all__ = ["apply_defaults", "merge_defaults", "resolve_missing_fields"]
