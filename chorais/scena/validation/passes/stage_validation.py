"""X.5.1.1 Stage Validation Pass.

Validates stage names, types, references, config schemas/defaults, and metadata.
Produces deterministic ValidatedStage output for downstream semantic passes.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.ast import MetadataAST, StageAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import ValidatedMetadata, ValidatedStage
from chorais.scena.validation.errors import error
from chorais.scena.validation.schemas import validate_config_schema, validate_metadata_schema
from chorais.scena.validation.utils import is_valid_identifier, sort_stages

from chorais.scena.validation.passes import ValidationPass

_RESERVED_STAGE_NAMES = {
    "scena",
    "metadata",
    "transition",
    "transitions",
    "overlay",
    "overlays",
    "expansion",
    "expansions",
    "default",
}

# "error" is admitted per the LE-M4 Model A′ narrow certified-surface addendum
# (WSLE-M4 authored ERROR stage): an authored error stage materialises with
# stage kind "error" and must pass stage-category validation. No other
# validation behaviour in this pass is relaxed; unknown categories/types
# remain SCENA_STAGE_UNKNOWN_TYPE REJECTED-LOUD.
_ALLOWED_STAGE_CATEGORIES = {"provider", "memory", "persona", "cluster", "custom", "tool", "error"}

_REFERENCE_KEY_TO_REGISTRY_CATEGORY = {
    "provider": "providers",
    "memory": "memory",
    "persona": "personas",
    "cluster": "clusters",
}


def _stage_path(stage: StageAST, *suffix: str) -> tuple[str, ...]:
    return ("scena", "stages", stage.name, *suffix)


def _to_scena_stage_error(err: ScenaValidationError, *, stage: StageAST, section: str) -> ScenaValidationError:
    """Map generic schema error codes to stage-specific validation codes."""
    mapping = {
        "X5-VAL-001": "SCENA_STAGE_CONFIG_MISSING_REQUIRED",
        "X5-VAL-002": "SCENA_STAGE_CONFIG_TYPE_MISMATCH",
        "X5-VAL-003": "SCENA_STAGE_CONFIG_INVALID_FIELD",
    }
    mapped_code = mapping.get(err.code, "SCENA_STAGE_CONFIG_INVALID_FIELD")
    ast_path = err.ast_path or _stage_path(stage, section)
    message = err.message
    return error(
        mapped_code,
        message,
        ast_path=ast_path,
        severity=err.severity,
        fix=err.suggested_fix,
    )


def _to_scena_stage_metadata_error(err: ScenaValidationError, *, stage: StageAST) -> ScenaValidationError:
    mapping = {
        "X5-VAL-002": "SCENA_STAGE_METADATA_TYPE_MISMATCH",
    }
    mapped_code = mapping.get(err.code, "SCENA_STAGE_METADATA_INVALID")
    ast_path = err.ast_path or _stage_path(stage, "metadata")
    return error(
        mapped_code,
        err.message,
        ast_path=ast_path,
        severity=err.severity,
        fix=err.suggested_fix,
    )


def _registry_contains(registry: Any, category: str, key: str) -> bool:
    if registry is None:
        return False
    try:
        category_registry = registry.get_registry(category)
    except Exception:
        return False

    try:
        return key in category_registry.list()
    except Exception:
        pass

    try:
        category_registry.get(key)
        return True
    except Exception:
        return False


def _get_stage_schema(ctx: Any, stage: StageAST) -> dict[str, Any] | None:
    schema = ctx.resolve_schema(stage.type)
    if schema is not None:
        return schema

    # Optional category-scoped fallback for setups that namespace schemas.
    declared_category = str(stage.config.get("kind") or stage.config.get("category") or "")
    if declared_category and declared_category in _ALLOWED_STAGE_CATEGORIES:
        namespaced = ctx.resolve_schema(f"{declared_category}:{stage.type}")
        if namespaced is not None:
            return namespaced
    return None


class StageValidationPass(ValidationPass):
    """Validates all stage definitions and constructs deterministic validated stages."""

    name = "stage_validation"

    def run(self, ctx: Any) -> None:
        seen_names: set[str] = set()
        validated_stages: list[ValidatedStage] = []

        for position, stage in enumerate(ctx.ast.stages):
            stage_errors: list[ScenaValidationError] = []

            # 1) Stage name validation
            if not stage.name or not is_valid_identifier(stage.name):
                stage_errors.append(
                    error(
                        "SCENA_STAGE_INVALID_NAME",
                        f"Invalid stage name '{stage.name}'",
                        ast_path=_stage_path(stage),
                        fix="Use a non-empty identifier (letters, digits, underscore; no leading digit)",
                    )
                )
            if stage.name in seen_names:
                stage_errors.append(
                    error(
                        "SCENA_STAGE_DUPLICATE_NAME",
                        f"Duplicate stage name '{stage.name}'",
                        ast_path=_stage_path(stage),
                        fix="Rename the stage to a unique identifier",
                    )
                )
            else:
                seen_names.add(stage.name)

            if stage.name in _RESERVED_STAGE_NAMES:
                stage_errors.append(
                    error(
                        "SCENA_STAGE_RESERVED_NAME",
                        f"Stage name '{stage.name}' is reserved",
                        ast_path=_stage_path(stage),
                        fix="Choose a non-reserved stage name",
                    )
                )

            # 2) Stage type/category validation
            declared_category = str(stage.config.get("kind") or stage.config.get("category") or "")
            if declared_category and declared_category not in _ALLOWED_STAGE_CATEGORIES:
                stage_errors.append(
                    error(
                        "SCENA_STAGE_UNKNOWN_TYPE",
                        f"Unknown stage category '{declared_category}' for stage '{stage.name}'",
                        ast_path=_stage_path(stage, "config", "kind"),
                    )
                )

            schema = _get_stage_schema(ctx, stage)
            if schema is None and stage.type not in _ALLOWED_STAGE_CATEGORIES:
                stage_errors.append(
                    error(
                        "SCENA_STAGE_UNKNOWN_TYPE",
                        f"Unknown stage type '{stage.type}' for stage '{stage.name}'",
                        ast_path=_stage_path(stage, "type"),
                        fix=f"Register schema for stage type '{stage.type}'",
                    )
                )

            schema_category = str((schema or {}).get("category") or "")
            if schema_category and declared_category and schema_category != declared_category:
                stage_errors.append(
                    error(
                        "SCENA_STAGE_TYPE_MISMATCH",
                        (
                            f"Stage '{stage.name}' category mismatch: "
                            f"declared '{declared_category}', schema expects '{schema_category}'"
                        ),
                        ast_path=_stage_path(stage, "type"),
                    )
                )

            # 3) Config validation + defaults
            raw_config = dict(stage.config) if stage.config else {}
            resolved_config = dict(raw_config)
            if schema is not None:
                resolved_config = ctx.apply_defaults(resolved_config, schema)

                config_errors = validate_config_schema(
                    resolved_config,
                    schema,
                    path_prefix=_stage_path(stage, "config"),
                )
                for err in config_errors:
                    stage_errors.append(_to_scena_stage_error(err, stage=stage, section="config"))

                # Unknown fields policy: default -> error when properties declared.
                properties = schema.get("properties", {}) if isinstance(schema, dict) else {}
                additional = schema.get("additionalProperties", False) if isinstance(schema, dict) else False
                if isinstance(properties, dict):
                    unknown_fields = sorted(k for k in resolved_config.keys() if k not in properties)
                    for field in unknown_fields:
                        if additional is True:
                            continue
                        severity = "warning" if additional == "warning" else "error"
                        stage_errors.append(
                            error(
                                "SCENA_STAGE_CONFIG_UNKNOWN_FIELD",
                                f"Unknown config field '{field}' in stage '{stage.name}'",
                                ast_path=_stage_path(stage, "config", field),
                                severity=severity,
                            )
                        )

            # 4) Metadata validation
            metadata_schema: dict[str, Any] | None = None
            if schema is not None and isinstance(schema.get("metadata_schema"), dict):
                metadata_schema = schema.get("metadata_schema")
            else:
                metadata_schema = ctx.resolve_schema(f"{stage.type}.metadata")

            metadata_obj = stage.metadata or MetadataAST()
            metadata_errors: list[ScenaValidationError] = []
            if metadata_schema is not None:
                for err in validate_metadata_schema(
                    metadata_obj,
                    metadata_schema,
                    path_prefix=_stage_path(stage, "metadata"),
                ):
                    mapped = _to_scena_stage_metadata_error(err, stage=stage)
                    metadata_errors.append(mapped)
                    stage_errors.append(mapped)

            # 5) Reference validation (provider/memory/persona/cluster + depends_on)
            for config_key, registry_category in _REFERENCE_KEY_TO_REGISTRY_CATEGORY.items():
                if config_key not in resolved_config:
                    continue
                reference = resolved_config[config_key]
                if not isinstance(reference, str) or not reference:
                    stage_errors.append(
                        error(
                            "SCENA_STAGE_REFERENCE_INVALID",
                            f"Stage '{stage.name}' has invalid {config_key} reference",
                            ast_path=_stage_path(stage, "config", config_key),
                        )
                    )
                    continue
                if ctx.registry is not None and not _registry_contains(ctx.registry, registry_category, reference):
                    stage_errors.append(
                        error(
                            "SCENA_STAGE_REFERENCE_UNKNOWN",
                            f"Unknown {config_key} reference '{reference}' in stage '{stage.name}'",
                            ast_path=_stage_path(stage, "config", config_key),
                            fix=f"Register '{reference}' in registry category '{registry_category}'",
                        )
                    )

            depends_on = resolved_config.get("depends_on")
            if isinstance(depends_on, str):
                dependencies = [depends_on]
            elif isinstance(depends_on, list):
                dependencies = [d for d in depends_on if isinstance(d, str)]
                if len(dependencies) != len(depends_on):
                    stage_errors.append(
                        error(
                            "SCENA_STAGE_REFERENCE_INVALID",
                            f"Stage '{stage.name}' has non-string entries in depends_on",
                            ast_path=_stage_path(stage, "config", "depends_on"),
                        )
                    )
            elif depends_on is None:
                dependencies = []
            else:
                dependencies = []
                stage_errors.append(
                    error(
                        "SCENA_STAGE_REFERENCE_INVALID",
                        f"Stage '{stage.name}' depends_on must be string or list of strings",
                        ast_path=_stage_path(stage, "config", "depends_on"),
                    )
                )

            for dep in dependencies:
                if dep == stage.name:
                    stage_errors.append(
                        error(
                            "SCENA_STAGE_REFERENCE_INVALID",
                            f"Stage '{stage.name}' cannot depend on itself",
                            ast_path=_stage_path(stage, "config", "depends_on"),
                        )
                    )
                    continue
                if dep not in {s.name for s in ctx.ast.stages}:
                    stage_errors.append(
                        error(
                            "SCENA_STAGE_REFERENCE_UNKNOWN",
                            f"Stage '{stage.name}' references unknown stage '{dep}'",
                            ast_path=_stage_path(stage, "config", "depends_on"),
                        )
                    )

            # Attach all stage errors to context deterministically via engine sort.
            for err in stage_errors:
                ctx.add_error(err)

            validated_metadata = ValidatedMetadata(
                values=dict(metadata_obj.values) if metadata_obj else {},
                schema=metadata_schema,
                errors=tuple(metadata_errors),
            )

            validated_stages.append(
                ValidatedStage(
                    name=stage.name,
                    type=stage.type,
                    config=resolved_config,
                    metadata=validated_metadata,
                    schema=schema,
                    # WU-2 §2.2 (S8): explicit authored order wins, else authored position.
                    source_order=(
                        stage.order
                        if isinstance(stage.order, int) and stage.order >= 0
                        else position
                    ),
                )
            )

        # 6) Deterministic ordering and stage index remap
        sorted_stages = sort_stages(validated_stages)
        ctx.validated_stages = tuple(sorted_stages)
        ctx.stage_index = {stage.name: idx for idx, stage in enumerate(sorted_stages)}
