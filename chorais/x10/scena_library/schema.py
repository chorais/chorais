from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

_SCHEMA_VERSION = "x10.scena.library.v1"
_ALLOWED_PARAMETER_TYPES = frozenset({"string", "int", "float", "bool"})
_NON_DETERMINISTIC_TOKENS = ("${RANDOM}", "{{now}}", "{{uuid}}", "{{timestamp}}")


class ScenaLibraryValidationError(ValueError):
    """Raised when scena library metadata or expansion input is invalid."""


@dataclass(frozen=True)
class TemplateParameter:
    name: str
    type: str
    required: bool
    default: Any = None

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "TemplateParameter":
        if not isinstance(payload, Mapping):
            raise ScenaLibraryValidationError("template parameter must be a mapping")

        name = payload.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ScenaLibraryValidationError("template parameter name must be a non-empty string")

        ptype = payload.get("type")
        if ptype not in _ALLOWED_PARAMETER_TYPES:
            raise ScenaLibraryValidationError(
                "template parameter type must be one of: "
                + ", ".join(sorted(_ALLOWED_PARAMETER_TYPES))
            )

        required = bool(payload.get("required", False))
        default = payload.get("default")
        if required and default is not None:
            raise ScenaLibraryValidationError(
                f"required template parameter '{name}' cannot define a default"
            )

        return TemplateParameter(name=name.strip(), type=str(ptype), required=required, default=default)


@dataclass(frozen=True)
class TemplateMetadata:
    template_id: str
    description: str
    expansion_metadata: Mapping[str, Any]
    scena_compatibility: Mapping[str, Any]
    deterministic_lowering_guarantees: tuple[str, ...]
    parameter_schema: tuple[TemplateParameter, ...]
    scena_source: str

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "TemplateMetadata":
        if not isinstance(payload, Mapping):
            raise ScenaLibraryValidationError("template metadata must be a mapping")

        template_id = payload.get("template_id")
        if not isinstance(template_id, str) or not template_id.strip():
            raise ScenaLibraryValidationError("template_id must be a non-empty string")

        description = payload.get("description")
        if not isinstance(description, str) or not description.strip():
            raise ScenaLibraryValidationError("template description must be a non-empty string")

        expansion_metadata = payload.get("expansion_metadata", {})
        if not isinstance(expansion_metadata, Mapping):
            raise ScenaLibraryValidationError("expansion_metadata must be a mapping")

        compatibility = payload.get("scena_compatibility", {})
        if not isinstance(compatibility, Mapping):
            raise ScenaLibraryValidationError("scena_compatibility must be a mapping")

        guarantees = payload.get("deterministic_lowering_guarantees")
        if not isinstance(guarantees, (list, tuple)) or not guarantees:
            raise ScenaLibraryValidationError(
                "deterministic_lowering_guarantees must be a non-empty list"
            )
        normalized_guarantees: list[str] = []
        for item in guarantees:
            if not isinstance(item, str) or not item.strip():
                raise ScenaLibraryValidationError(
                    "deterministic_lowering_guarantees must contain non-empty strings"
                )
            normalized_guarantees.append(item.strip())

        raw_schema = payload.get("parameter_schema")
        if not isinstance(raw_schema, (list, tuple)):
            raise ScenaLibraryValidationError("parameter_schema must be a list")
        schema = tuple(TemplateParameter.from_dict(item) for item in raw_schema)

        scena_source = payload.get("scena_source")
        if not isinstance(scena_source, str) or not scena_source.strip():
            raise ScenaLibraryValidationError("scena_source must be a non-empty string")

        if "${scena_name}" not in scena_source:
            raise ScenaLibraryValidationError(
                f"template '{template_id}' scena_source must include '${{scena_name}}' placeholder"
            )
        if "scena >" not in scena_source or "run {" not in scena_source:
            raise ScenaLibraryValidationError(
                f"template '{template_id}' scena_source is incompatible with frozen scena shape"
            )

        return TemplateMetadata(
            template_id=template_id.strip(),
            description=description.strip(),
            expansion_metadata=dict(
                sorted((str(k), v) for k, v in expansion_metadata.items())
            ),
            scena_compatibility=dict(sorted((str(k), v) for k, v in compatibility.items())),
            deterministic_lowering_guarantees=tuple(sorted(set(normalized_guarantees))),
            parameter_schema=tuple(sorted(schema, key=lambda item: item.name)),
            scena_source=scena_source,
        )


@dataclass(frozen=True)
class MacroParameter:
    name: str
    type: str
    required: bool

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "MacroParameter":
        if not isinstance(payload, Mapping):
            raise ScenaLibraryValidationError("macro parameter must be a mapping")

        name = payload.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ScenaLibraryValidationError("macro parameter name must be a non-empty string")

        ptype = payload.get("type")
        if ptype not in _ALLOWED_PARAMETER_TYPES:
            raise ScenaLibraryValidationError(
                "macro parameter type must be one of: "
                + ", ".join(sorted(_ALLOWED_PARAMETER_TYPES))
            )

        return MacroParameter(name=name.strip(), type=str(ptype), required=bool(payload.get("required", False)))


@dataclass(frozen=True)
class MacroMetadata:
    macro_id: str
    description: str
    template_id: str
    parameter_schema: tuple[MacroParameter, ...]
    expansion_mapping: Mapping[str, Any]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "MacroMetadata":
        if not isinstance(payload, Mapping):
            raise ScenaLibraryValidationError("macro metadata must be a mapping")

        macro_id = payload.get("macro_id")
        if not isinstance(macro_id, str) or not macro_id.strip():
            raise ScenaLibraryValidationError("macro_id must be a non-empty string")

        description = payload.get("description")
        if not isinstance(description, str) or not description.strip():
            raise ScenaLibraryValidationError("macro description must be a non-empty string")

        template_id = payload.get("template_id")
        if not isinstance(template_id, str) or not template_id.strip():
            raise ScenaLibraryValidationError("macro template_id must be a non-empty string")

        raw_schema = payload.get("parameter_schema")
        if not isinstance(raw_schema, (list, tuple)):
            raise ScenaLibraryValidationError("macro parameter_schema must be a list")
        schema = tuple(MacroParameter.from_dict(item) for item in raw_schema)

        mapping = payload.get("expansion_mapping")
        if not isinstance(mapping, Mapping):
            raise ScenaLibraryValidationError("macro expansion_mapping must be a mapping")

        return MacroMetadata(
            macro_id=macro_id.strip(),
            description=description.strip(),
            template_id=template_id.strip(),
            parameter_schema=tuple(sorted(schema, key=lambda item: item.name)),
            expansion_mapping=dict(sorted((str(k), v) for k, v in mapping.items())),
        )


@dataclass(frozen=True)
class ScenaLibraryMetadata:
    schema_version: str
    library_id: str
    version: str
    metadata: Mapping[str, Any]
    templates: tuple[TemplateMetadata, ...]
    macros: tuple[MacroMetadata, ...]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "ScenaLibraryMetadata":
        if not isinstance(payload, Mapping):
            raise ScenaLibraryValidationError("library payload must be a mapping")

        schema_version = payload.get("schema_version")
        if schema_version != _SCHEMA_VERSION:
            raise ScenaLibraryValidationError(
                f"schema_version must be '{_SCHEMA_VERSION}'"
            )

        library_id = payload.get("library_id")
        if not isinstance(library_id, str) or not library_id.strip():
            raise ScenaLibraryValidationError("library_id must be a non-empty string")

        version = payload.get("version")
        if not isinstance(version, str) or not version.strip():
            raise ScenaLibraryValidationError("version must be a non-empty string")

        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise ScenaLibraryValidationError("metadata must be a mapping")

        templates_raw = payload.get("templates")
        if not isinstance(templates_raw, (list, tuple)) or not templates_raw:
            raise ScenaLibraryValidationError("templates must be a non-empty list")
        templates = tuple(TemplateMetadata.from_dict(item) for item in templates_raw)

        macros_raw = payload.get("macros")
        if not isinstance(macros_raw, (list, tuple)) or not macros_raw:
            raise ScenaLibraryValidationError("macros must be a non-empty list")
        macros = tuple(MacroMetadata.from_dict(item) for item in macros_raw)

        template_ids = {template.template_id for template in templates}
        if len(template_ids) != len(templates):
            raise ScenaLibraryValidationError("template_id values must be unique")

        macro_ids = {macro.macro_id for macro in macros}
        if len(macro_ids) != len(macros):
            raise ScenaLibraryValidationError("macro_id values must be unique")

        missing = [macro.template_id for macro in macros if macro.template_id not in template_ids]
        if missing:
            raise ScenaLibraryValidationError(
                "macro references unknown template_id values: " + ", ".join(sorted(set(missing)))
            )

        return ScenaLibraryMetadata(
            schema_version=schema_version,
            library_id=library_id.strip(),
            version=version.strip(),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
            templates=tuple(sorted(templates, key=lambda item: item.template_id)),
            macros=tuple(sorted(macros, key=lambda item: item.macro_id)),
        )


def ensure_deterministic_parameters(values: Mapping[str, Any]) -> None:
    """Reject non-deterministic expansion parameter patterns."""

    if not isinstance(values, Mapping):
        raise ScenaLibraryValidationError("expansion parameters must be a mapping")

    for key, value in values.items():
        if not isinstance(key, str) or not key:
            raise ScenaLibraryValidationError("expansion parameter keys must be non-empty strings")

        if isinstance(value, str):
            stripped = value.strip()
            for token in _NON_DETERMINISTIC_TOKENS:
                if token in stripped:
                    raise ScenaLibraryValidationError(
                        f"parameter '{key}' includes non-deterministic token '{token}'"
                    )
            continue

        if isinstance(value, (int, float, bool)):
            continue

        raise ScenaLibraryValidationError(
            f"parameter '{key}' uses unsupported type '{type(value).__name__}'"
        )


__all__ = [
    "MacroMetadata",
    "MacroParameter",
    "ScenaLibraryMetadata",
    "ScenaLibraryValidationError",
    "TemplateMetadata",
    "TemplateParameter",
    "ensure_deterministic_parameters",
]
