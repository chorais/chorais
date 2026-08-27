"""X.5.1.5 Version Validation Pass.

Validates semantic version format/components, compatibility against current
engine support windows, feature deprecations, and optional semver constraints.
"""

from __future__ import annotations

import re
from typing import Any

from chorais.scena.validated import ValidatedMetadata
from chorais.scena.validation.errors import error
from chorais.scena.validation.passes import ValidationPass
from chorais.scena.validation.utils import sort_dict_by_key, sort_errors
from chorais.scena.versioning import (
    CURRENT_ENGINE_VERSION,
    DEPRECATED_SCENA_BELOW_VERSION,
    MAX_SUPPORTED_SCENA_VERSION,
    MIN_SUPPORTED_SCENA_VERSION,
    ScenaVersion,
    VersionCompatibility,
    compare_versions,
    parse_version,
)

_IDENTIFIER = re.compile(r"^[0-9A-Za-z-]+$")
_CONSTRAINT = re.compile(r"^(>=|<=|>|<|==|\^|~)?\s*(.+)$")
# Support both 2-part (1.0) and 3-part (1.0.0) semantic versions
_STRICT_SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)(?:\.(0|[1-9]\d*))?"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


def _version_path(*parts: str) -> tuple[str, ...]:
    return ("scena", "version", *parts)


def _metadata_path(*parts: str) -> tuple[str, ...]:
    return ("scena", "metadata", *parts)


def _should_attach_version_metadata(root_values: dict[str, Any]) -> bool:
    version_keys = {
        "engine_version",
        "min_supported_version",
        "max_supported_version",
        "deprecated_below_version",
        "requires",
        "features",
        "feature_deprecations",
    }
    return any(key in root_values for key in version_keys)


def _valid_dot_identifiers(raw: str) -> bool:
    if not isinstance(raw, str) or not raw:
        return False
    parts = raw.split(".")
    if any(not part for part in parts):
        return False
    return all(bool(_IDENTIFIER.match(part)) for part in parts)


def _parse_version_or_error(raw: Any) -> ScenaVersion | None:
    if not isinstance(raw, str) or not raw.strip():
        return None
    if _STRICT_SEMVER.match(raw.strip()) is None:
        return None
    try:
        return parse_version(raw.strip())
    except Exception:
        return None


def _iter_constraints(raw: Any) -> list[str]:
    if raw is None:
        return []
    if isinstance(raw, str):
        pieces = [p.strip() for p in raw.split(",")]
        return [p for p in pieces if p]
    if isinstance(raw, (list, tuple)):
        values = [str(item).strip() for item in raw if str(item).strip()]
        expanded: list[str] = []
        for item in values:
            expanded.extend([p.strip() for p in item.split(",") if p.strip()])
        return expanded
    return []


def _split_prerelease(raw: str | None) -> list[str | int] | None:
    if raw is None:
        return None
    parts: list[str | int] = []
    for piece in raw.split("."):
        if piece.isdigit():
            parts.append(int(piece))
        else:
            parts.append(piece)
    return parts


def _semver_compare(a: ScenaVersion, b: ScenaVersion) -> int:
    core_a = (a.major, a.minor, a.patch)
    core_b = (b.major, b.minor, b.patch)
    if core_a < core_b:
        return -1
    if core_a > core_b:
        return 1

    pre_a = _split_prerelease(a.prerelease)
    pre_b = _split_prerelease(b.prerelease)
    if pre_a is None and pre_b is None:
        return 0
    if pre_a is None:
        return 1
    if pre_b is None:
        return -1

    for left, right in zip(pre_a, pre_b):
        if left == right:
            continue
        if isinstance(left, int) and isinstance(right, int):
            return -1 if left < right else 1
        if isinstance(left, int):
            return -1
        if isinstance(right, int):
            return 1
        return -1 if str(left) < str(right) else 1

    if len(pre_a) < len(pre_b):
        return -1
    if len(pre_a) > len(pre_b):
        return 1
    return 0


def _constraint_satisfied(version: ScenaVersion, expression: str) -> tuple[bool, str | None]:
    match = _CONSTRAINT.match(expression.strip())
    if match is None:
        return False, "invalid"

    op = match.group(1) or "=="
    rhs_raw = (match.group(2) or "").strip()
    rhs = _parse_version_or_error(rhs_raw)
    if rhs is None:
        return False, "invalid"

    cmp = _semver_compare(version, rhs)
    if op == ">=":
        return cmp >= 0, None
    if op == "<=":
        return cmp <= 0, None
    if op == ">":
        return cmp > 0, None
    if op == "<":
        return cmp < 0, None
    if op == "==":
        return cmp == 0, None
    if op == "^":
        return (version.major == rhs.major and cmp >= 0), None
    if op == "~":
        return (version.major == rhs.major and version.minor == rhs.minor and cmp >= 0), None
    return False, "invalid"


class VersionValidationPass(ValidationPass):
    """Validate scena version metadata and semantic compatibility constraints."""

    name = "version_validation"

    def run(self, ctx: Any) -> None:
        errs = []
        constraint_results: list[dict[str, Any]] = []
        feature_results: list[dict[str, Any]] = []

        raw_version = getattr(ctx.ast.version, "raw", None)
        if not isinstance(raw_version, str) or not raw_version.strip():
            errs.append(
                error(
                    "SCENA_VERSION_MISSING",
                    "Scena version is required",
                    ast_path=_version_path(),
                )
            )
            for e in sort_errors(errs):
                ctx.add_error(e)
            return

        raw_version = raw_version.strip()
        parsed = _parse_version_or_error(raw_version)
        if parsed is None:
            errs.append(
                error(
                    "SCENA_VERSION_INVALID_FORMAT",
                    f"Invalid semantic version format '{raw_version}'",
                    ast_path=_version_path("raw"),
                )
            )
            for e in sort_errors(errs):
                ctx.add_error(e)
            return

        for key in ("major", "minor", "patch"):
            value = getattr(ctx.ast.version, key, None)
            if not isinstance(value, int) or value < 0:
                errs.append(
                    error(
                        "SCENA_VERSION_INVALID_COMPONENT",
                        f"Version component '{key}' must be a non-negative integer",
                        ast_path=_version_path(key),
                    )
                )

        component_pairs = (
            ("major", parsed.major),
            ("minor", parsed.minor),
            ("patch", parsed.patch),
        )
        for key, parsed_value in component_pairs:
            value = getattr(ctx.ast.version, key, None)
            if isinstance(value, int) and value != parsed_value:
                errs.append(
                    error(
                        "SCENA_VERSION_INVALID_COMPONENT",
                        (
                            f"Version component '{key}' ({value}) does not match "
                            f"parsed raw version value ({parsed_value})"
                        ),
                        ast_path=_version_path(key),
                    )
                )

        if parsed.prerelease is not None and not _valid_dot_identifiers(parsed.prerelease):
            errs.append(
                error(
                    "SCENA_VERSION_INVALID_PRERELEASE",
                    f"Invalid prerelease metadata '{parsed.prerelease}'",
                    ast_path=_version_path("prerelease"),
                )
            )

        if parsed.build is not None and not _valid_dot_identifiers(parsed.build):
            errs.append(
                error(
                    "SCENA_VERSION_INVALID_BUILD",
                    f"Invalid build metadata '{parsed.build}'",
                    ast_path=_version_path("build"),
                )
            )

        root_values: dict[str, Any] = {}
        if ctx.validated_metadata is not None:
            root_values = dict(ctx.validated_metadata.values)
        elif ctx.ast.metadata is not None:
            root_values = dict(ctx.ast.metadata.values)

        engine_version = _parse_version_or_error(root_values.get("engine_version") or str(CURRENT_ENGINE_VERSION))
        min_supported = _parse_version_or_error(
            root_values.get("min_supported_version") or str(MIN_SUPPORTED_SCENA_VERSION)
        )
        max_supported = _parse_version_or_error(
            root_values.get("max_supported_version") or str(MAX_SUPPORTED_SCENA_VERSION)
        )
        deprecated_below = _parse_version_or_error(
            root_values.get("deprecated_below_version") or str(DEPRECATED_SCENA_BELOW_VERSION)
        )

        if min_supported is not None and _semver_compare(parsed, min_supported) < 0:
            errs.append(
                error(
                    "SCENA_VERSION_INCOMPATIBLE",
                    f"Version '{parsed}' is below minimum supported '{min_supported}'",
                    ast_path=_version_path("compatibility"),
                )
            )

        if max_supported is not None and _semver_compare(parsed, max_supported) > 0:
            errs.append(
                error(
                    "SCENA_VERSION_INCOMPATIBLE",
                    f"Version '{parsed}' exceeds maximum supported '{max_supported}'",
                    ast_path=_version_path("compatibility"),
                )
            )

        if deprecated_below is not None and _semver_compare(parsed, deprecated_below) < 0:
            errs.append(
                error(
                    "SCENA_VERSION_DEPRECATED",
                    f"Version '{parsed}' is deprecated (recommended >= {deprecated_below})",
                    ast_path=_version_path("compatibility"),
                )
            )

        if engine_version is not None:
            if parsed.major != engine_version.major:
                errs.append(
                    error(
                        "SCENA_VERSION_INCOMPATIBLE",
                        (
                            f"Major version mismatch: scena '{parsed}' "
                            f"vs engine '{engine_version}'"
                        ),
                        ast_path=_version_path("compatibility"),
                    )
                )
            elif parsed.minor != engine_version.minor:
                errs.append(
                    error(
                        "SCENA_VERSION_MINOR_MISMATCH",
                        (
                            f"Minor version differs: scena '{parsed.minor}' "
                            f"vs engine '{engine_version.minor}'"
                        ),
                        ast_path=_version_path("compatibility"),
                        severity="warning",
                    )
                )

        constraint_values = _iter_constraints(root_values.get("requires"))
        for idx, constraint in enumerate(constraint_values):
            satisfied, reason = _constraint_satisfied(parsed, constraint)
            if reason == "invalid":
                constraint_results.append(
                    sort_dict_by_key(
                        {
                            "constraint": constraint,
                            "index": idx,
                            "status": "invalid",
                        }
                    )
                )
                errs.append(
                    error(
                        "SCENA_VERSION_CONSTRAINT_INVALID",
                        f"Invalid version constraint '{constraint}'",
                        ast_path=_metadata_path("requires", str(idx)),
                    )
                )
                continue
            if not satisfied:
                constraint_results.append(
                    sort_dict_by_key(
                        {
                            "constraint": constraint,
                            "index": idx,
                            "status": "unsatisfied",
                        }
                    )
                )
                errs.append(
                    error(
                        "SCENA_VERSION_CONSTRAINT_UNSATISFIED",
                        f"Version '{parsed}' does not satisfy constraint '{constraint}'",
                        ast_path=_metadata_path("requires", str(idx)),
                    )
                )
            else:
                constraint_results.append(
                    sort_dict_by_key(
                        {
                            "constraint": constraint,
                            "index": idx,
                            "status": "satisfied",
                        }
                    )
                )

        used_features = root_values.get("features")
        feature_rules = root_values.get("feature_deprecations")
        if isinstance(used_features, list) and isinstance(feature_rules, dict):
            for feature in sorted(f for f in used_features if isinstance(f, str)):
                rule = feature_rules.get(feature)
                if not isinstance(rule, dict):
                    continue
                deprecated_in = _parse_version_or_error(rule.get("deprecated_in"))
                removed_in = _parse_version_or_error(rule.get("removed_in"))
                if removed_in is not None and _semver_compare(parsed, removed_in) >= 0:
                    feature_results.append(
                        sort_dict_by_key(
                            {
                                "feature": feature,
                                "status": "removed",
                                "deprecated_in": str(deprecated_in) if deprecated_in is not None else None,
                                "removed_in": str(removed_in),
                            }
                        )
                    )
                    errs.append(
                        error(
                            "SCENA_VERSION_FEATURE_REMOVED",
                            (
                                f"Feature '{feature}' was removed in version "
                                f"{removed_in}"
                            ),
                            ast_path=_metadata_path("features", feature),
                        )
                    )
                elif deprecated_in is not None and _semver_compare(parsed, deprecated_in) >= 0:
                    feature_results.append(
                        sort_dict_by_key(
                            {
                                "feature": feature,
                                "status": "deprecated",
                                "deprecated_in": str(deprecated_in),
                                "removed_in": str(removed_in) if removed_in is not None else None,
                            }
                        )
                    )
                    errs.append(
                        error(
                            "SCENA_VERSION_FEATURE_DEPRECATED",
                            (
                                f"Feature '{feature}' is deprecated since "
                                f"{deprecated_in}"
                            ),
                            ast_path=_metadata_path("features", feature),
                            severity="warning",
                        )
                    )
                else:
                    feature_results.append(
                        sort_dict_by_key(
                            {
                                "feature": feature,
                                "status": "supported",
                                "deprecated_in": str(deprecated_in) if deprecated_in is not None else None,
                                "removed_in": str(removed_in) if removed_in is not None else None,
                            }
                        )
                    )

        hard_errors = [e for e in errs if e.severity == "error"]
        warnings = [e for e in errs if e.severity != "error"]
        compatibility = VersionCompatibility(
            is_compatible=len(hard_errors) == 0,
            reason="compatible" if len(hard_errors) == 0 else "incompatible",
            breaking_changes=[e.message for e in hard_errors] or None,
            warnings=[e.message for e in warnings] or None,
        )

        base_meta = ctx.validated_metadata or ValidatedMetadata(values=root_values)
        if _should_attach_version_metadata(root_values):
            version_meta = sort_dict_by_key(
                {
                    "scena_version": str(parsed),
                    "engine_version": str(engine_version) if engine_version is not None else None,
                    "min_supported_version": str(min_supported) if min_supported is not None else None,
                    "max_supported_version": str(max_supported) if max_supported is not None else None,
                    "deprecated_below_version": (
                        str(deprecated_below) if deprecated_below is not None else None
                    ),
                    "compatibility": compatibility.to_dict(),
                    "constraints": constraint_results,
                    "deprecations": feature_results,
                }
            )
            merged = dict(base_meta.values)
            merged["_version"] = version_meta
            ctx.validated_metadata = ValidatedMetadata(
                values=sort_dict_by_key(merged),
                schema=base_meta.schema,
                errors=base_meta.errors,
            )
        else:
            ctx.validated_metadata = base_meta

        for e in sort_errors(errs):
            ctx.add_error(e)


__all__ = ["VersionValidationPass"]
