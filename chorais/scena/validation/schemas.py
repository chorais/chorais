"""Schema validation utilities for scena validation passes (X.5.1.8).

Implements a lightweight schema validation system used by stage, metadata,
and config validation passes (X.5.1.1–X.5.1.3).

Schema format (simplified JSON Schema):
    {
        "required": ["field1", "field2"],          # required field names
        "properties": {
            "field1": {"type": "string"},
            "field2": {"type": "number"},
            "field3": {"type": "boolean"},
            "field4": {"type": "string", "enum": ["a", "b"]},
            "field5": {"type": "list", "items": {"type": "string"}},
            "field6": {"type": ["string", "number"]},  # union
            "nested": {
                "type": "dict",
                "required": ["key"],
                "properties": {"key": {"type": "string"}},
            },
        },
        "defaults": {"field1": "default_value"},
    }

Supported types: "string", "number", "boolean", "list", "dict", "any".
NOTE: booleans are never accepted as "number" (bool is a subclass of int).
"""

from __future__ import annotations

from typing import Any

from chorais.scena.errors import ScenaValidationError
from chorais.scena.validation.errors import (
    error_for_invalid_enum,
    error_for_invalid_type,
    error_for_missing,
)

# ── Type dispatch ──────────────────────────────────────────────────────────

_TYPE_CHECKERS: dict[str, type | tuple[type, ...]] = {
    "string": str,
    "number": (int, float),
    "boolean": bool,
    "list": (list, tuple),
    "dict": dict,
    "any": object,
}


def _type_matches(value: Any, type_name: str) -> bool:
    """Return True if *value* satisfies the named schema type."""
    if type_name == "any":
        return True
    checker = _TYPE_CHECKERS.get(type_name)
    if checker is None:
        return True  # unknown type — let it through
    # booleans must match "boolean" only, never "string" or "number"
    if type_name in ("string", "number") and isinstance(value, bool):
        return False
    return isinstance(value, checker)


# ── Core field validator ────────────────────────────────────────────────────

def _validate_field(
    field_name: str,
    value: Any,
    field_schema: dict[str, Any],
    ast_path: tuple[str, ...],
) -> list[ScenaValidationError]:
    """Validate a single field value against its field schema definition."""
    errors: list[ScenaValidationError] = []
    type_name = field_schema.get("type", "any")

    # Union types (list of type names)
    if isinstance(type_name, list):
        if not any(_type_matches(value, t) for t in type_name):
            errors.append(
                error_for_invalid_type(
                    field_name,
                    " | ".join(type_name),
                    value,
                    ast_path=ast_path,
                )
            )
        return errors

    # Single type check
    if not _type_matches(value, type_name):
        errors.append(
            error_for_invalid_type(field_name, type_name, value, ast_path=ast_path)
        )
        return errors  # stop here; subsequent checks are meaningless

    # Enum check
    if "enum" in field_schema and value not in field_schema["enum"]:
        errors.append(
            error_for_invalid_enum(
                field_name,
                value,
                field_schema["enum"],
                ast_path=ast_path,
            )
        )

    # Nested dict schema
    if type_name == "dict" and isinstance(value, dict):
        nested_schema: dict[str, Any] = {}
        if "required" in field_schema:
            nested_schema["required"] = field_schema["required"]
        if "properties" in field_schema:
            nested_schema["properties"] = field_schema["properties"]
        if nested_schema:
            errors.extend(validate_schema(value, nested_schema, path_prefix=ast_path))

    # List items schema
    if type_name == "list" and isinstance(value, (list, tuple)):
        items_schema = field_schema.get("items")
        if items_schema and "type" in items_schema:
            item_type = items_schema["type"]
            for idx, item in enumerate(value):
                if not _type_matches(item, item_type):
                    item_path = ast_path + (str(idx),)
                    errors.append(
                        error_for_invalid_type(
                            f"{field_name}[{idx}]",
                            item_type,
                            item,
                            ast_path=item_path,
                        )
                    )

    return errors


# ── Public validating functions ────────────────────────────────────────────

def validate_schema(
    value: dict[str, Any],
    schema: dict[str, Any],
    *,
    path_prefix: tuple[str, ...] = (),
) -> list[ScenaValidationError]:
    """Validate a dict against a schema definition.

    Checks required fields, type constraints, enum membership, nested dicts,
    and list item types.

    Args:
        value: The dict to validate.
        schema: Schema definition (see module docstring for format).
        path_prefix: Optional tuple prepended to each error's ast_path.

    Returns:
        List of ScenaValidationError; empty if valid.
    """
    errors: list[ScenaValidationError] = []

    if not isinstance(value, dict):
        errors.append(
            error_for_invalid_type("(root)", "dict", value, ast_path=path_prefix)
        )
        return errors

    required: list[str] = schema.get("required", [])
    properties: dict[str, Any] = schema.get("properties", {})

    for field_name in required:
        if field_name not in value:
            errors.append(
                error_for_missing(field_name, ast_path=path_prefix + (field_name,))
            )

    for field_name, field_schema in properties.items():
        if field_name not in value:
            continue  # required check already handled absence
        errors.extend(
            _validate_field(
                field_name,
                value[field_name],
                field_schema,
                path_prefix + (field_name,),
            )
        )

    return errors


def validate_metadata_schema(
    metadata: Any,
    schema: dict[str, Any],
    *,
    path_prefix: tuple[str, ...] = ("scena", "metadata"),
) -> list[ScenaValidationError]:
    """Validate a metadata object against a metadata schema.

    Accepts MetadataAST / ValidatedMetadata instances (with a ``values``
    attribute) as well as plain dicts.

    Args:
        metadata: Metadata object or plain dict to validate.
        schema: Schema definition.
        path_prefix: AST path prefix for all error locations.

    Returns:
        List of ScenaValidationError; empty if valid.
    """
    if metadata is None:
        if schema.get("required"):
            from chorais.scena.validation.errors import error as make_error

            return [
                make_error(
                    "X5-VAL-001",
                    "Metadata is required but was not provided",
                    ast_path=path_prefix,
                )
            ]
        return []

    # Extract dict-like value map from metadata node or use dict directly
    raw = getattr(metadata, "values", metadata)
    values: dict[str, Any] = dict(raw) if raw is not None else {}
    return validate_schema(values, schema, path_prefix=path_prefix)


def validate_config_schema(
    config: Any,
    schema: dict[str, Any],
    *,
    path_prefix: tuple[str, ...] = ("scena", "stages"),
) -> list[ScenaValidationError]:
    """Validate a stage/provider/memory config against a schema.

    Args:
        config: Config dict (or any dict-like mapping).
        schema: Schema definition.
        path_prefix: AST path prefix for all error locations.

    Returns:
        List of ScenaValidationError; empty if valid.
    """
    config_dict: dict[str, Any] = dict(config) if config else {}
    return validate_schema(config_dict, schema, path_prefix=path_prefix)


__all__ = [
    "validate_schema",
    "validate_metadata_schema",
    "validate_config_schema",
]
