"""X.5.1.4 Overlay & Expansion Pre-Validation Pass.

Performs structural and reference checks for overlays and expansions before
X.5.2 expansion execution. Ensures deterministic validated overlay/expansion
outputs and attaches scoped validation errors.
"""

from __future__ import annotations

from typing import Any

from chorais.scena.ast import ExpansionAST, OverlayAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import ValidatedExpansion, ValidatedMetadata, ValidatedOverlay
from chorais.scena.validation.errors import error
from chorais.scena.validation.schemas import validate_config_schema, validate_metadata_schema
from chorais.scena.validation.utils import (
    is_dict,
    is_valid_identifier,
    sort_dict_by_key,
    sort_stages,
)

from chorais.scena.validation.passes import ValidationPass

_ALLOWED_OVERLAY_TARGET_KINDS = {"provider", "memory", "persona", "cluster"}


def _overlay_path(overlay: OverlayAST, *parts: str) -> tuple[str, ...]:
    return ("scena", "overlays", overlay.target, *parts)


def _expansion_path(expansion: ExpansionAST, *parts: str) -> tuple[str, ...]:
    return ("scena", "expansions", expansion.name, *parts)


def _stage_kind(stage: Any) -> str:
    declared = str(stage.config.get("kind") or stage.config.get("category") or "").strip()
    return declared or stage.type


def _map_overlay_patch_error(err: ScenaValidationError, *, overlay: OverlayAST) -> ScenaValidationError:
    code = {
        "X5-VAL-002": "SCENA_OVERLAY_TYPE_MISMATCH",
    }.get(err.code, "SCENA_OVERLAY_INVALID_PATCH")
    return error(
        code,
        err.message,
        ast_path=err.ast_path or _overlay_path(overlay, "patch"),
        severity=err.severity,
        fix=err.suggested_fix,
    )


class OverlayExpansionPreValidationPass(ValidationPass):
    """Validate overlays/expansions for safe expansion-phase application."""

    name = "overlay_expansion_prevalidation"

    def run(self, ctx: Any) -> None:
        # Use already-materialized validated metadata where available.
        overlay_meta_by_target: dict[str, ValidatedMetadata] = {
            o.target: o.metadata
            for o in (ctx.validated_overlays or ())
            if o.metadata is not None
        }
        expansion_meta_by_name: dict[str, ValidatedMetadata] = {
            e.name: e.metadata
            for e in (ctx.validated_expansions or ())
            if e.metadata is not None
        }

        stage_map = {s.name: s for s in ctx.ast.stages}
        expansion_names = [exp.name for exp in ctx.ast.expansions]
        expansion_name_set = set(expansion_names)
        overlay_targets = {ov.target for ov in ctx.ast.overlays}
        transition_edges = {f"{t.from_}:{t.to}" for t in ctx.ast.transitions}

        overlay_errors_by_target: dict[str, list[ScenaValidationError]] = {}

        # 1) Overlay validation
        for overlay in ctx.ast.overlays:
            errs: list[ScenaValidationError] = []
            stage = ctx.resolve_stage(overlay.target)
            if stage is None:
                errs.append(
                    error(
                        "SCENA_OVERLAY_UNKNOWN_TARGET",
                        f"Overlay target '{overlay.target}' does not exist",
                        ast_path=_overlay_path(overlay, "target"),
                    )
                )
            else:
                kind = _stage_kind(stage)
                if kind not in _ALLOWED_OVERLAY_TARGET_KINDS:
                    errs.append(
                        error(
                            "SCENA_OVERLAY_INVALID_TARGET_TYPE",
                            f"Overlay target '{overlay.target}' has invalid kind '{kind}'",
                            ast_path=_overlay_path(overlay, "target"),
                        )
                    )

            patch = dict(overlay.values) if overlay.values else {}
            if not is_dict(patch):
                errs.append(
                    error(
                        "SCENA_OVERLAY_INVALID_PATCH",
                        "Overlay patch must be a dictionary",
                        ast_path=_overlay_path(overlay, "patch"),
                    )
                )
                patch = {}

            target_schema = None
            if stage is not None:
                for vs in ctx.validated_stages:
                    if vs.name == stage.name:
                        target_schema = vs.schema
                        break

            if target_schema is not None and hasattr(target_schema, "get"):
                patch_errors = validate_config_schema(
                    patch,
                    target_schema,
                    path_prefix=_overlay_path(overlay, "patch"),
                )
                for pe in patch_errors:
                    errs.append(_map_overlay_patch_error(pe, overlay=overlay))

                props = target_schema.get("properties", {})
                additional = target_schema.get("additionalProperties", False)
                if isinstance(props, dict):
                    for key in sorted(k for k in patch if k not in props):
                        if additional is True:
                            continue
                        severity = "warning" if additional == "warning" else "error"
                        errs.append(
                            error(
                                "SCENA_OVERLAY_UNKNOWN_FIELD",
                                f"Unknown overlay field '{key}' for target '{overlay.target}'",
                                ast_path=_overlay_path(overlay, "patch", key),
                                severity=severity,
                            )
                        )

                immutable_fields = target_schema.get("immutable_fields", [])
                if isinstance(immutable_fields, list):
                    for field in immutable_fields:
                        if field in patch:
                            errs.append(
                                error(
                                    "SCENA_OVERLAY_INVALID_PATCH",
                                    f"Overlay cannot modify immutable field '{field}'",
                                    ast_path=_overlay_path(overlay, "patch", str(field)),
                                )
                            )

            if overlay.metadata is not None:
                meta_schema = (
                    ctx.resolve_metadata_schema("overlay.metadata")
                    or ctx.resolve_metadata_schema("metadata")
                )
                if meta_schema is not None:
                    for me in validate_metadata_schema(
                        overlay.metadata,
                        meta_schema,
                        path_prefix=_overlay_path(overlay, "metadata"),
                    ):
                        errs.append(
                            error(
                                "SCENA_OVERLAY_METADATA_INVALID",
                                me.message,
                                ast_path=me.ast_path or _overlay_path(overlay, "metadata"),
                                severity=me.severity,
                                fix=me.suggested_fix,
                            )
                        )

            for e in errs:
                ctx.add_error(e)
            overlay_errors_by_target.setdefault(overlay.target, []).extend(errs)

        # 2) Expansion validation + shallow cycle detection
        expansion_errors_by_name: dict[str, list[ScenaValidationError]] = {
            name: [] for name in expansion_names
        }
        source_map: dict[str, str] = {}

        for exp in ctx.ast.expansions:
            errs = expansion_errors_by_name.setdefault(exp.name, [])

            if not exp.name or not is_valid_identifier(exp.name):
                errs.append(
                    error(
                        "SCENA_EXPANSION_INVALID_NAME",
                        f"Invalid expansion name '{exp.name}'",
                        ast_path=_expansion_path(exp, "name"),
                    )
                )

            # In this AST model, expansion body is represented by `stages` and `source`.
            if not isinstance(exp.stages, tuple):
                errs.append(
                    error(
                        "SCENA_EXPANSION_INVALID_BODY",
                        "Expansion stages must be a tuple of stage definitions",
                        ast_path=_expansion_path(exp, "stages"),
                    )
                )

            for stg in exp.stages:
                if not is_valid_identifier(stg.name):
                    errs.append(
                        error(
                            "SCENA_EXPANSION_SCHEMA_MISMATCH",
                            f"Expansion '{exp.name}' contains invalid stage name '{stg.name}'",
                            ast_path=_expansion_path(exp, "stages", stg.name),
                        )
                    )

            if exp.source is not None:
                source_map[exp.name] = exp.source
                if exp.source == exp.name:
                    errs.append(
                        error(
                            "SCENA_EXPANSION_SELF_REFERENCE",
                            f"Expansion '{exp.name}' cannot reference itself",
                            ast_path=_expansion_path(exp, "source"),
                        )
                    )

                if exp.source in overlay_targets or exp.source in transition_edges:
                    errs.append(
                        error(
                            "SCENA_EXPANSION_INVALID_REFERENCE",
                            f"Expansion '{exp.name}' references invalid source '{exp.source}'",
                            ast_path=_expansion_path(exp, "source"),
                        )
                    )
                elif exp.source not in stage_map and exp.source not in expansion_name_set:
                    errs.append(
                        error(
                            "SCENA_EXPANSION_UNKNOWN_REFERENCE",
                            f"Expansion '{exp.name}' references unknown source '{exp.source}'",
                            ast_path=_expansion_path(exp, "source"),
                        )
                    )

            if exp.metadata is not None:
                meta_schema = (
                    ctx.resolve_metadata_schema("expansion.metadata")
                    or ctx.resolve_metadata_schema("metadata")
                )
                if meta_schema is not None:
                    for me in validate_metadata_schema(
                        exp.metadata,
                        meta_schema,
                        path_prefix=_expansion_path(exp, "metadata"),
                    ):
                        errs.append(
                            error(
                                "SCENA_EXPANSION_METADATA_INVALID",
                                me.message,
                                ast_path=me.ast_path or _expansion_path(exp, "metadata"),
                                severity=me.severity,
                                fix=me.suggested_fix,
                            )
                        )

        # Duplicate expansion names and immediate two-node cycles.
        seen: set[str] = set()
        for name in expansion_names:
            if name in seen:
                expansion_errors_by_name.setdefault(name, []).append(
                    error(
                        "SCENA_EXPANSION_CYCLE_DETECTED",
                        f"Repeated expansion name '{name}' detected",
                        ast_path=("scena", "expansions", name),
                    )
                )
            seen.add(name)

        for a, b in source_map.items():
            if source_map.get(b) == a and a != b:
                expansion_errors_by_name.setdefault(a, []).append(
                    error(
                        "SCENA_EXPANSION_CYCLE_DETECTED",
                        f"Two-node expansion cycle detected: {a} <-> {b}",
                        ast_path=("scena", "expansions", a, "source"),
                    )
                )

        for errs in expansion_errors_by_name.values():
            for e in errs:
                ctx.add_error(e)

        # 3) Construct deterministic validated overlays/expansions
        overlays_sorted = sorted(ctx.ast.overlays, key=lambda o: o.target)
        validated_overlays: list[ValidatedOverlay] = []
        for ov in overlays_sorted:
            errs = overlay_errors_by_target.get(ov.target, [])
            hard = [e for e in errs if e.severity == "error"]
            validated_overlays.append(
                ValidatedOverlay(
                    target=ov.target,
                    patch=sort_dict_by_key(dict(ov.values) if ov.values else {}),
                    metadata=overlay_meta_by_target.get(ov.target, ValidatedMetadata(values={})),
                    is_valid=len(hard) == 0,
                    error=hard[0] if hard else None,
                )
            )

        expansions_sorted = sorted(ctx.ast.expansions, key=lambda e: e.name)
        validated_expansions: list[ValidatedExpansion] = []
        for exp in expansions_sorted:
            errs = expansion_errors_by_name.get(exp.name, [])
            hard = [e for e in errs if e.severity == "error"]
            body = {
                "source": exp.source,
                "stages": [
                    {"name": s.name, "type": s.type}
                    for s in sort_stages(list(exp.stages))
                ],
            }
            validated_expansions.append(
                ValidatedExpansion(
                    name=exp.name,
                    body=sort_dict_by_key(body),
                    metadata=expansion_meta_by_name.get(exp.name, ValidatedMetadata(values={})),
                    is_valid=len(hard) == 0,
                    error=hard[0] if hard else None,
                )
            )

        ctx.validated_overlays = tuple(validated_overlays)
        ctx.validated_expansions = tuple(validated_expansions)


__all__ = ["OverlayExpansionPreValidationPass"]
