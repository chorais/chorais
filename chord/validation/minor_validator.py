from __future__ import annotations

from dataclasses import dataclass
import re

from chord.ir.types import (
    AssemblyIR,
    ChordFileIR,
    ClusterIR,
    ExpansionIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    PersonaIR,
    FilterCallIR,
    StringIR,
    ValueIR,
)

_ALLOWED_MINOR_PROFILE = "minor"
_ALLOWED_EXPANSION_CATEGORIES = {
    "providers",
    "memory",
    "safety",
    "cognition",
    "persona",
    "cluster",
    "assembly",
    "composition",
    "general",
}
_ALLOWED_COGNITION_FIELDS = {"style", "tone", "persona_traits", "description"}
_ALLOWED_MEMORY_FIELDS = {"enabled", "scope"}
_ALLOWED_SAFETY_FIELDS = {"allow", "deny"}
_RESERVED_IMPORT_FIELD_NAMES = {
    "plugin_imports",
    "workspace_imports",
    "dynamic_imports",
}


@dataclass(slots=True)
class MinorValidationIssue:
    code: str
    message: str
    path: str


class MinorProfileError(Exception):
    def __init__(self, issues: list[MinorValidationIssue]):
        self.issues = issues
        super().__init__(f"Minor validation failed with {len(issues)} issue(s)")


class MinorDisallowedConstructError(MinorProfileError):
    pass


class MinorInvalidImportError(MinorProfileError):
    pass


class MinorAdvancedFeatureError(MinorProfileError):
    pass


def _effective_profile(profile: str | None) -> str:
    if profile is None:
        return "major"
    return profile


def _collect_interpolations(path: str, value: ValueIR) -> list[tuple[str, InterpolationIR]]:
    found: list[tuple[str, InterpolationIR]] = []

    if isinstance(value, InterpolatedStringIR):
        for idx, part in enumerate(value.parts):
            if isinstance(part, InterpolationIR):
                found.append((f"{path}.parts[{idx}]", part))
        return found

    if isinstance(value, ListIR):
        for idx, item in enumerate(value.items):
            found.extend(_collect_interpolations(f"{path}.items[{idx}]", item))
        return found

    if isinstance(value, MapIR):
        for key, item in value.entries.items():
            found.extend(_collect_interpolations(f"{path}.entries[{key}]", item))
        return found

    return found


def _classify_error(issues: list[MinorValidationIssue]) -> type[MinorProfileError]:
    if not issues:
        return MinorProfileError

    codes = {issue.code for issue in issues}
    if all(code.startswith("minor.invalid_import") for code in codes):
        return MinorInvalidImportError
    if all(code.startswith("minor.advanced") for code in codes):
        return MinorAdvancedFeatureError
    return MinorDisallowedConstructError


def _validate_minor_persona(
    issues: list[MinorValidationIssue],
    key: str,
    persona: PersonaIR,
) -> None:
    if _effective_profile(persona.profile) != _ALLOWED_MINOR_PROFILE:
        return

    for field_name in persona.config.keys():
        issues.append(
            MinorValidationIssue(
                code="minor.disallowed.persona_config",
                message=f"Minor persona disallows config field '{field_name}'",
                path=f"file.personas[{key}].config[{field_name}]",
            )
        )

    for field_name, field_value in persona.cognition.items():
        path = f"file.personas[{key}].cognition[{field_name}]"

        if field_name in _RESERVED_IMPORT_FIELD_NAMES:
            issues.append(
                MinorValidationIssue(
                    code="minor.invalid_import.persona",
                    message=f"Minor persona disallows '{field_name}'",
                    path=path,
                )
            )
            continue

        if field_name in {"memory", "safety"}:
            if not isinstance(field_value, MapIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.disallowed.persona_structure",
                        message=f"Minor persona field '{field_name}' must be a map",
                        path=path,
                    )
                )
                continue

            allowed = _ALLOWED_MEMORY_FIELDS if field_name == "memory" else _ALLOWED_SAFETY_FIELDS
            for nested_key in field_value.entries.keys():
                if nested_key not in allowed:
                    issues.append(
                        MinorValidationIssue(
                            code="minor.advanced.persona_field",
                            message=(
                                f"Minor persona {field_name} field '{nested_key}' is advanced "
                                "and disallowed"
                            ),
                            path=f"{path}.{nested_key}",
                        )
                    )
            continue

        if field_name in {"provider", "tool", "tools", "pipe", "pipes"}:
            if field_name in {"tool", "tools", "pipe", "pipes"}:
                issues.append(
                    MinorValidationIssue(
                        code="minor.disallowed.persona_construct",
                        message=f"Minor persona disallows '{field_name}'",
                        path=path,
                    )
                )
                continue

            if not isinstance(field_value, StringIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.advanced.provider_config",
                        message="Minor persona provider must be a simple string declaration",
                        path=path,
                    )
                )
            continue

        if field_name not in _ALLOWED_COGNITION_FIELDS:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.persona_field",
                    message=f"Minor persona advanced cognition field '{field_name}' is disallowed",
                    path=path,
                )
            )


def _validate_minor_cluster(
    issues: list[MinorValidationIssue],
    key: str,
    cluster: ClusterIR,
) -> None:
    if _effective_profile(cluster.profile) != _ALLOWED_MINOR_PROFILE:
        return

    for field_name in cluster.config.keys():
        issues.append(
            MinorValidationIssue(
                code="minor.disallowed.cluster_config",
                message=f"Minor cluster disallows config field '{field_name}'",
                path=f"file.clusters[{key}].config[{field_name}]",
            )
        )

    for field_name, field_value in cluster.cognition.items():
        path = f"file.clusters[{key}].cognition[{field_name}]"

        if field_name in _RESERVED_IMPORT_FIELD_NAMES:
            issues.append(
                MinorValidationIssue(
                    code="minor.invalid_import.cluster",
                    message=f"Minor cluster disallows '{field_name}'",
                    path=path,
                )
            )
            continue

        if field_name in {
            "governance_boundaries",
            "interaction_rights",
            "consensus_behaviour",
            "aggregation_modes",
            "transformation_rules",
            "authority_model",
            "behaviour_modes",
            "metadata_requirements",
            "metadata_propagation",
            "io_schema",
            "io_multiplicity",
        }:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.cluster_orchestration",
                    message=f"Minor cluster orchestration metadata field '{field_name}' is disallowed",
                    path=path,
                )
            )
            continue

        if field_name in {"memory", "safety"}:
            if not isinstance(field_value, MapIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.disallowed.cluster_structure",
                        message=f"Minor cluster field '{field_name}' must be a map",
                        path=path,
                    )
                )
                continue

            allowed = _ALLOWED_MEMORY_FIELDS if field_name == "memory" else _ALLOWED_SAFETY_FIELDS
            for nested_key in field_value.entries.keys():
                if nested_key not in allowed:
                    issues.append(
                        MinorValidationIssue(
                            code="minor.advanced.cluster_field",
                            message=(
                                f"Minor cluster {field_name} field '{nested_key}' is advanced "
                                "and disallowed"
                            ),
                            path=f"{path}.{nested_key}",
                        )
                    )
            continue

        if field_name in {"provider", "tool", "tools", "pipe", "pipes"}:
            if field_name in {"tool", "tools", "pipe", "pipes"}:
                issues.append(
                    MinorValidationIssue(
                        code="minor.disallowed.cluster_construct",
                        message=f"Minor cluster disallows '{field_name}'",
                        path=path,
                    )
                )
                continue

            if not isinstance(field_value, StringIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.advanced.provider_config",
                        message="Minor cluster provider must be a simple string declaration",
                        path=path,
                    )
                )
            continue

        if field_name not in _ALLOWED_COGNITION_FIELDS:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.cluster_field",
                    message=f"Minor cluster advanced cognition field '{field_name}' is disallowed",
                    path=path,
                )
            )


def _validate_minor_assembly(
    issues: list[MinorValidationIssue],
    key: str,
    assembly: AssemblyIR,
) -> None:
    if _effective_profile(assembly.profile) != _ALLOWED_MINOR_PROFILE:
        return

    for use_idx, use in enumerate(assembly.uses):
        issues.append(
            MinorValidationIssue(
                code="minor.invalid_import.uses_kind",
                message=(
                    "Minor assembly uses may only reference expansions; "
                    f"found {use.kind} {use.name}@{use.version}"
                ),
                path=f"file.assemblies[{key}].uses[{use_idx}]",
            )
        )

    for metadata_key in assembly.metadata.keys():
        issues.append(
            MinorValidationIssue(
                code="minor.advanced.assembly_metadata",
                message=f"Minor assembly disallows metadata field '{metadata_key}'",
                path=f"file.assemblies[{key}].metadata[{metadata_key}]",
            )
        )

    if assembly.overrides:
        issues.append(
            MinorValidationIssue(
                code="minor.advanced.overrides",
                message="Minor assembly disallows overrides",
                path=f"file.assemblies[{key}].overrides",
            )
        )

    for node_id, node in assembly.nodes.items():
        base_path = f"file.assemblies[{key}].nodes[{node_id}]"

        if node.execution:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.execution_flags",
                    message="Minor assembly disallows execution flags",
                    path=f"{base_path}.execution",
                )
            )

        if node.routing:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.routing",
                    message="Minor assembly disallows advanced routing",
                    path=f"{base_path}.routing",
                )
            )

        if node.generic_blocks:
            issues.append(
                MinorValidationIssue(
                    code="minor.advanced.node_blocks",
                    message="Minor assembly disallows custom node blocks",
                    path=f"{base_path}.generic_blocks",
                )
            )

        for provider_key, provider_value in node.providers.items():
            provider_path = f"{base_path}.providers[{provider_key}]"
            if isinstance(provider_value, MapIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.advanced.provider_config",
                        message="Minor assembly disallows provider config maps",
                        path=provider_path,
                    )
                )
            elif not isinstance(provider_value, StringIR):
                issues.append(
                    MinorValidationIssue(
                        code="minor.advanced.provider_config",
                        message="Minor assembly providers must be simple strings",
                        path=provider_path,
                    )
                )

        value_maps: list[tuple[str, dict[str, ValueIR]]] = [
            (f"{base_path}.args", node.args),
            (f"{base_path}.models", node.models),
            (f"{base_path}.memory", node.memory),
        ]
        for map_path, mapping in value_maps:
            for field_name, field_value in mapping.items():
                if field_name in {"tools", "tool", "pipes", "pipe"}:
                    issues.append(
                        MinorValidationIssue(
                            code="minor.disallowed.custom_tool_or_pipe",
                            message=f"Minor assembly disallows field '{field_name}'",
                            path=f"{map_path}[{field_name}]",
                        )
                    )

                for interp_path, interpolation in _collect_interpolations(
                    f"{map_path}[{field_name}]",
                    field_value,
                ):
                    if interpolation.filters and any(isinstance(f, FilterCallIR) for f in interpolation.filters):
                        issues.append(
                            MinorValidationIssue(
                                code="minor.disallowed.custom_filter",
                                message="Minor assembly disallows interpolation filters",
                                path=f"{interp_path}.filters",
                            )
                        )
                    if interpolation.format is not None:
                        issues.append(
                            MinorValidationIssue(
                                code="minor.advanced.interpolation_format",
                                message="Minor assembly disallows interpolation format specifiers",
                                path=f"{interp_path}.format",
                            )
                        )
                    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", ".".join(interpolation.reference.path)):
                        issues.append(
                            MinorValidationIssue(
                                code="minor.advanced.interpolation_reference",
                                message="Minor assembly interpolation only allows ${var} references",
                                path=f"{interp_path}.reference",
                            )
                        )



def _validate_minor_expansions(
    issues: list[MinorValidationIssue],
    file_ir: ChordFileIR,
) -> None:
    known_expansions = {
        (exp.category, exp.name, exp.version)
        for exp in file_ir.expansions.values()
        if isinstance(exp, ExpansionIR)
    }

    for key, exp in file_ir.expansions.items():
        if not isinstance(exp, ExpansionIR):
            continue

        for dep_idx, dep in enumerate(exp.uses):
            dep_path = f"file.expansions[{key}].uses[{dep_idx}]"
            if dep.category not in _ALLOWED_EXPANSION_CATEGORIES:
                issues.append(
                    MinorValidationIssue(
                        code="minor.invalid_import.expansion_category",
                        message=f"Unknown expansion category '{dep.category}'",
                        path=f"{dep_path}.category",
                    )
                )
            if (dep.category, dep.name, dep.version) not in known_expansions:
                # Minor mode allows using external expansion layers, so this only rejects
                # explicit plugin/workspace/dynamic pseudo-categories that are represented in fields.
                continue


def validate_minor(ir: ChordFileIR) -> None:
    if not isinstance(ir, ChordFileIR):
        raise MinorDisallowedConstructError(
            [
                MinorValidationIssue(
                    code="minor.disallowed.invalid_root",
                    message="validate_minor expects ChordFileIR",
                    path="file",
                )
            ]
        )

    issues: list[MinorValidationIssue] = []

    for key, persona in ir.personas.items():
        if isinstance(persona, PersonaIR):
            _validate_minor_persona(issues, key, persona)

    for key, cluster in ir.clusters.items():
        if isinstance(cluster, ClusterIR):
            _validate_minor_cluster(issues, key, cluster)

    for key, assembly in ir.assemblies.items():
        if isinstance(assembly, AssemblyIR):
            _validate_minor_assembly(issues, key, assembly)

    _validate_minor_expansions(issues, ir)

    if issues:
        raise _classify_error(issues)(issues)


__all__ = [
    "MinorAdvancedFeatureError",
    "MinorDisallowedConstructError",
    "MinorInvalidImportError",
    "MinorProfileError",
    "MinorValidationIssue",
    "validate_minor",
]
