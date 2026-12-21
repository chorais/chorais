from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any

from chord.ir.builder import (
    WS3_BINDING_ROOT_NAMES,
    _classify_conditional_references,
    _iter_reference_operands,
    _validate_binding_operand_dict,
    _validate_condition_operand_dict,
)
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    AssemblyIR,
    BranchIR,
    AssemblyRefIR,
    BindingDeclIR,
    BooleanIR,
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    ConditionalIR,
    DependencyIR,
    DenyIR,
    EdgeIR,
    ForEachIR,
    ExecutionFlagsIR,
    ExpansionDependencyIR,
    ExpansionIR,
    ErrorRouteIR,
    EventRouteIR,
    GraphDirectiveIR,
    GraphIR,
    HookIR,
    HeredocIR,
    InterpolatedStringIR,
    InterpolationIR,
    IngressIR,
    IngressEntryIR,
    InvocationIR,
    ListIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NameVersionRef,
    NodeIR,
    NullIR,
    NumberIR,
    OverrideIR,
    FilterCallIR,
    PersonaIR,
    ProviderConfigIR,
    ReferenceIR,
    ResourceCategoryIR,
    RegistryOverlayIR,
    ResourcesIR,
    RunChorusIR,
    RoutingIR,
    SafetyConfigIR,
    ScenaIR,
    ScalarIR,
    SignalIR,
    StringIR,
    UseIR,
    ValueIR,
)
from chord.validation.minor_validator import validate_minor


@dataclass(slots=True)
class IRValidationIssue:
    code: str
    message: str
    path: str
    severity: str = "error"


class IRValidationError(Exception):
    def __init__(self, issues: list[IRValidationIssue]):
        self.issues = issues
        summary = f"IR validation failed with {len(issues)} issue(s)"
        super().__init__(summary)


class DuplicateIdentifierError(IRValidationError):
    pass


class UnknownReferenceError(IRValidationError):
    pass


class InvalidValueError(IRValidationError):
    pass


class InvalidGraphError(IRValidationError):
    pass


class InvalidOverrideError(IRValidationError):
    pass


class InvalidStructureError(IRValidationError):
    pass


class ExpansionCategoryValidationError(IRValidationError):
    pass


class ChorusIRValidationError(IRValidationError):
    pass


class ChorusValidationError(ChorusIRValidationError):
    pass


class ChorusRoutingError(ChorusIRValidationError):
    pass


class ChorusAssemblyReferenceError(ChorusIRValidationError):
    pass


class ScenaIRValidationError(IRValidationError):
    pass


class ScenaArtifactFilterError(ScenaIRValidationError):
    pass


class ScenaRegistryOverlayError(ScenaIRValidationError):
    pass


class ScenaValidationError(ScenaIRValidationError):
    pass


class ScenaResourceError(ScenaValidationError):
    pass


class ScenaIngressError(ScenaValidationError):
    pass


class ScenaArtifactPatternError(ScenaArtifactFilterError):
    pass


class ScenaRegistryError(ScenaRegistryOverlayError):
    pass


class ScenaRunChorusError(ScenaValidationError):
    pass


class IRValidator:
    _IDENTIFIER_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
    _VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
    _SIZE_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)?(?:KB|MB|GB|TB)$", re.IGNORECASE)
    _BANDWIDTH_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)?(?:K|M|G|T)bps$", re.IGNORECASE)
    _DURATION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)?(?:ms|s|m|h)$", re.IGNORECASE)
    _EXPOSURE_VALUES = {"public", "internal", "admin"}
    _EXPANSION_CATEGORIES = {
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
    _MINOR_ALLOWED_PROFILES = {"minor", "major"}
    _MINOR_DISALLOWED_PERSONA_FIELDS = {
        "reasoning_modality",
        "cognitive_priorities",
        "weighting_preferences",
        "temperament",
        "signature_hierarchy",
        "composability",
        "weights",
        "inheritance_rules",
        "governance_boundaries",
        "interaction_rights",
        "epistemic_operations",
        "consensus_behaviour",
        "aggregation_modes",
        "quantitative_capabilities",
        "transformation_rules",
        "authority_model",
        "behaviour_modes",
        "metadata_requirements",
        "metadata_propagation",
        "io_schema",
        "io_multiplicity",
    }
    _MINOR_DISALLOWED_CLUSTER_FIELDS = {
        "reasoning_modality",
        "cognitive_priorities",
        "weighting_preferences",
        "temperament",
        "signature_hierarchy",
        "composability",
        "weights",
        "inheritance_rules",
        "governance_boundaries",
        "interaction_rights",
        "epistemic_operations",
        "consensus_behaviour",
        "aggregation_modes",
        "quantitative_capabilities",
        "transformation_rules",
        "authority_model",
        "behaviour_modes",
        "metadata_requirements",
        "metadata_propagation",
        "io_schema",
        "io_multiplicity",
    }

    def __init__(self):
        pass

    def _error_type_for_issues(
        self, issues: list[IRValidationIssue]
    ) -> type[IRValidationError]:
        if not issues:
            return IRValidationError

        codes = {issue.code for issue in issues}

        if all(code.startswith("chorus.routing.") for code in codes):
            return ChorusRoutingError

        if all(code.startswith("chorus.assemblies.") for code in codes):
            return ChorusAssemblyReferenceError

        if all(code.startswith("chorus.") for code in codes):
            return ChorusValidationError

        if all(code.startswith("scena.registry.") for code in codes):
            return ScenaRegistryError

        if all(code.startswith("scena.resources.") for code in codes):
            return ScenaResourceError

        if all(code.startswith("scena.ingress.") for code in codes):
            return ScenaIngressError

        if all(code.startswith("scena.run.") for code in codes):
            return ScenaRunChorusError

        if all(
            code.startswith("scena.allow.")
            or code.startswith("scena.deny.")
            or code.startswith("scena.artifact_filter.")
            for code in codes
        ):
            return ScenaArtifactPatternError

        if all(code.startswith("scena.") for code in codes):
            return ScenaValidationError

        if all("duplicate" in code for code in codes):
            return DuplicateIdentifierError

        if all(code.startswith("assembly.overrides.") for code in codes):
            return InvalidOverrideError

        if all(code.startswith("assembly.graph.") for code in codes):
            return InvalidGraphError

        if all(
            code.startswith("value.")
            or code in {"assembly.nodes.invalid_block_type", "assembly.outputs.invalid_reference_structure"}
            for code in codes
        ):
            return InvalidValueError

        if all("unknown" in code or code.endswith("invalid_reference_path") for code in codes):
            return UnknownReferenceError

        if all(
            code in {
                "expansion.category.invalid",
                "expansion.uses.invalid_category",
            }
            for code in codes
        ):
            return ExpansionCategoryValidationError

        return InvalidStructureError

    @staticmethod
    def _effective_profile(profile: str | None) -> str:
        if profile is None:
            return "major"
        return profile

    def _validate_profile_literal(
        self,
        issues: list[IRValidationIssue],
        path: str,
        profile: object,
    ):
        if profile is None:
            return
        if not isinstance(profile, str):
            issues.append(
                IRValidationIssue(
                    code="minor.profile.invalid",
                    message="profile must be string or None",
                    path=path,
                )
            )
            return
        if profile not in self._MINOR_ALLOWED_PROFILES:
            issues.append(
                IRValidationIssue(
                    code="minor.profile.invalid",
                    message="profile must be 'minor', 'major', or None",
                    path=path,
                )
            )

    def _collect_interpolations(
        self,
        path: str,
        value: ValueIR,
    ) -> list[tuple[str, InterpolationIR]]:
        found: list[tuple[str, InterpolationIR]] = []
        if isinstance(value, InterpolatedStringIR):
            for idx, part in enumerate(value.parts):
                if isinstance(part, InterpolationIR):
                    found.append((f"{path}.parts[{idx}]", part))
            return found
        if isinstance(value, ListIR):
            for idx, item in enumerate(value.items):
                found.extend(self._collect_interpolations(f"{path}.items[{idx}]", item))
            return found
        if isinstance(value, MapIR):
            for key, item in value.entries.items():
                found.extend(self._collect_interpolations(f"{path}.entries[{key}]", item))
            return found
        return found

    def _validate_minor_memory_block(
        self,
        issues: list[IRValidationIssue],
        base_path: str,
        memory: ValueIR,
    ):
        if not isinstance(memory, MapIR):
            return
        allowed_keys = {"enabled", "scope"}
        for key in memory.entries:
            if key not in allowed_keys:
                issues.append(
                    IRValidationIssue(
                        code="minor.memory.advanced_field_disallowed",
                        message=f"Minor profile disallows advanced memory field '{key}'",
                        path=f"{base_path}[{key}]",
                    )
                )

    def _validate_minor_persona(self, issues: list[IRValidationIssue], key: str, persona_ir: PersonaIR):
        if self._effective_profile(persona_ir.profile) != "minor":
            return
        for field_name in persona_ir.cognition.keys():
            if field_name in self._MINOR_DISALLOWED_PERSONA_FIELDS:
                issues.append(
                    IRValidationIssue(
                        code="minor.persona.disallowed_field",
                        message=f"Minor persona disallows field '{field_name}'",
                        path=f"file.personas[{key}].cognition[{field_name}]",
                    )
                )

        for field_name in persona_ir.config.keys():
            issues.append(
                IRValidationIssue(
                    code="minor.persona.disallowed_field",
                    message=f"Minor persona disallows config field '{field_name}'",
                    path=f"file.personas[{key}].config[{field_name}]",
                )
            )

        memory_val = persona_ir.cognition.get("memory")
        if isinstance(memory_val, ValueIR):
            self._validate_minor_memory_block(
                issues,
                f"file.personas[{key}].cognition[memory]",
                memory_val,
            )

    def _validate_minor_cluster(self, issues: list[IRValidationIssue], key: str, cluster_ir: ClusterIR):
        if self._effective_profile(cluster_ir.profile) != "minor":
            return

        for field_name in cluster_ir.cognition.keys():
            if field_name in self._MINOR_DISALLOWED_CLUSTER_FIELDS:
                issues.append(
                    IRValidationIssue(
                        code="minor.cluster.disallowed_field",
                        message=f"Minor cluster disallows field '{field_name}'",
                        path=f"file.clusters[{key}].cognition[{field_name}]",
                    )
                )

        for field_name in cluster_ir.config.keys():
            issues.append(
                IRValidationIssue(
                    code="minor.cluster.disallowed_field",
                    message=f"Minor cluster disallows config field '{field_name}'",
                    path=f"file.clusters[{key}].config[{field_name}]",
                )
            )

        memory_val = cluster_ir.cognition.get("memory")
        if isinstance(memory_val, ValueIR):
            self._validate_minor_memory_block(
                issues,
                f"file.clusters[{key}].cognition[memory]",
                memory_val,
            )

    def _validate_minor_assembly(self, issues: list[IRValidationIssue], key: str, assembly_ir: AssemblyIR):
        if self._effective_profile(assembly_ir.profile) != "minor":
            return

        for metadata_key in assembly_ir.metadata.keys():
            if metadata_key != "tags":
                issues.append(
                    IRValidationIssue(
                        code="minor.assembly.disallowed_metadata",
                        message=f"Minor assembly disallows metadata field '{metadata_key}'",
                        path=f"file.assemblies[{key}].metadata[{metadata_key}]",
                    )
                )

        for node_id, node in assembly_ir.nodes.items():
            base_path = f"file.assemblies[{key}].nodes[{node_id}]"
            if node.execution:
                issues.append(
                    IRValidationIssue(
                        code="minor.assembly.execution_flags_disallowed",
                        message="Minor assembly disallows execution flags",
                        path=f"{base_path}.execution",
                    )
                )

            for provider_key, provider_value in node.providers.items():
                provider_path = f"{base_path}.providers[{provider_key}]"
                if isinstance(provider_value, MapIR):
                    issues.append(
                        IRValidationIssue(
                            code="minor.assembly.advanced_provider_config_disallowed",
                            message="Minor assembly disallows provider configuration blocks",
                            path=provider_path,
                        )
                    )
                elif isinstance(provider_value, ReferenceIR):
                    if len(provider_value.path) != 1:
                        issues.append(
                            IRValidationIssue(
                                code="minor.assembly.advanced_provider_config_disallowed",
                                message="Minor assembly provider references must be simple identifiers",
                                path=f"{provider_path}.path",
                            )
                        )

            value_maps: list[tuple[str, dict[str, ValueIR]]] = [
                (f"{base_path}.args", node.args),
                (f"{base_path}.routing", node.routing),
                (f"{base_path}.models", node.models),
                (f"{base_path}.memory", node.memory),
            ]
            for block_name, block in node.generic_blocks.items():
                value_maps.append((f"{base_path}.generic_blocks[{block_name}]", block))

            for map_path, mapping in value_maps:
                for field_name, field_value in mapping.items():
                    for interp_path, interpolation in self._collect_interpolations(
                        f"{map_path}[{field_name}]", field_value
                    ):
                        if interpolation.filters:
                            issues.append(
                                IRValidationIssue(
                                    code="minor.assembly.complex_interpolation_disallowed",
                                    message="Minor assembly disallows interpolation filters",
                                    path=f"{interp_path}.filters",
                                )
                            )
                        if interpolation.format is not None:
                            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", interpolation.format):
                                issues.append(
                                    IRValidationIssue(
                                        code="minor.assembly.complex_interpolation_disallowed",
                                        message="Minor assembly interpolation format must be a simple shorthand",
                                        path=f"{interp_path}.format",
                                    )
                                )

    def _validate_minor_profiles_in_file(self, issues: list[IRValidationIssue], file_ir: ChordFileIR):
        for key, persona_ir in file_ir.personas.items():
            if isinstance(persona_ir, PersonaIR):
                self._validate_minor_persona(issues, key, persona_ir)

        for key, cluster_ir in file_ir.clusters.items():
            if isinstance(cluster_ir, ClusterIR):
                self._validate_minor_cluster(issues, key, cluster_ir)

        for key, assembly_ir in file_ir.assemblies.items():
            if isinstance(assembly_ir, AssemblyIR):
                self._validate_minor_assembly(issues, key, assembly_ir)

    def _raise_validation_error(self, issues: list[IRValidationIssue]):
        error_cls = self._error_type_for_issues(issues)
        raise error_cls(issues)

    def _check_name_version_uniqueness(
        self,
        issues: list[IRValidationIssue],
        category: str,
        items: dict,
    ):
        """Validate uniqueness of name+version pairs within a top-level category."""
        seen: dict[tuple[str, str], str] = {}
        for key, item in items.items():
            name = getattr(item, "name", None)
            version = getattr(item, "version", None)
            if not isinstance(name, str) or not isinstance(version, str):
                # Type-specific validators report shape errors; skip uniqueness for malformed entries.
                continue

            pair = (name, version)  # case-sensitive by design
            if pair in seen:
                first_key = seen[pair]
                issues.append(
                    IRValidationIssue(
                        code=f"file.{category}.duplicate_name_version",
                        message=(
                            f"Duplicate {category[:-1]} declaration for {name}@{version} "
                            f"(keys: {first_key}, {key})"
                        ),
                        path=f"file.{category}[{key}]",
                    )
                )
            else:
                seen[pair] = str(key)

    def _validate_assembly_uses_in_file(
        self,
        issues: list[IRValidationIssue],
        assembly_key: str,
        assembly_ir: AssemblyIR,
        known_personas: set[tuple[str, str]],
        known_clusters: set[tuple[str, str]],
    ):
        aliases: set[str] = set()

        for idx, use in enumerate(assembly_ir.uses):
            path = f"file.assemblies[{assembly_key}].uses[{idx}]"

            if use.kind not in {"persona", "cluster"}:
                issues.append(
                    IRValidationIssue(
                        code="assembly.uses.unknown_kind",
                        message=f"Use kind must be 'persona' or 'cluster', got {use.kind}",
                        path=f"{path}.kind",
                    )
                )
                continue

            alias = use.alias
            if alias in aliases:
                issues.append(
                    IRValidationIssue(
                        code="assembly.uses.duplicate_alias",
                        message=f"Duplicate use alias in assembly: {alias}",
                        path=f"{path}.alias",
                    )
                )
            else:
                aliases.add(alias)

            pair = (use.name, use.version)
            known = known_personas if use.kind == "persona" else known_clusters
            known_names = {name for name, _ in known}

            if use.name not in known_names:
                issues.append(
                    IRValidationIssue(
                        code="assembly.uses.unknown_target",
                        message=f"Unknown {use.kind} name referenced by use: {use.name}",
                        path=f"{path}.name",
                    )
                )
                continue

            if pair not in known:
                issues.append(
                    IRValidationIssue(
                        code="assembly.uses.unknown_version",
                        message=(
                            f"Unknown {use.kind} version for {use.name}: {use.version}"
                        ),
                        path=f"{path}.version",
                    )
                )

    def _validate_value_ir(
        self,
        issues: list[IRValidationIssue],
        path: str,
        value: object,
    ):
        if not isinstance(value, ValueIR):
            issues.append(
                IRValidationIssue(
                    code="value.invalid_type",
                    message="Expected ValueIR instance",
                    path=path,
                )
            )
            return

        if isinstance(value, StringIR):
            if not isinstance(value.value, str):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="StringIR.value must be a string",
                        path=f"{path}.value",
                    )
                )
            return

        if isinstance(value, NumberIR):
            if not (
                isinstance(value.value, (int, float))
                and not isinstance(value.value, bool)
            ):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="NumberIR.value must be int or float",
                        path=f"{path}.value",
                    )
                )
            return

        if isinstance(value, BooleanIR):
            if not isinstance(value.value, bool):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="BooleanIR.value must be bool",
                        path=f"{path}.value",
                    )
                )
            return

        if isinstance(value, NullIR):
            return

        if isinstance(value, ListIR):
            if not isinstance(value.items, list):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="ListIR.items must be list[ValueIR]",
                        path=f"{path}.items",
                    )
                )
                return
            for idx, item in enumerate(value.items):
                self._validate_value_ir(issues, f"{path}.items[{idx}]", item)
            return

        if isinstance(value, MapIR):
            if not isinstance(value.entries, dict):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="MapIR.entries must be dict[str, ValueIR]",
                        path=f"{path}.entries",
                    )
                )
                return
            for k, v in value.entries.items():
                if not isinstance(k, str):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_type",
                            message="MapIR.entries keys must be strings",
                            path=f"{path}.entries",
                        )
                    )
                    continue
                self._validate_value_ir(issues, f"{path}.entries[{k}]", v)
            return

        if isinstance(value, ReferenceIR):
            if not isinstance(value.path, list):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_reference_path",
                        message="ReferenceIR.path must be list[str]",
                        path=f"{path}.path",
                    )
                )
                return
            for idx, part in enumerate(value.path):
                if not isinstance(part, str):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_reference_path",
                            message="ReferenceIR.path entries must be strings",
                            path=f"{path}.path[{idx}]",
                        )
                    )
                    continue
                # WS6-D D2 (LANG-AP27/AP30, L5-AC05): bracket and numeric-segment
                # indices share one canonical form. A multi-digit ordinal with a
                # leading zero is non-canonical and fails explicitly at the
                # validator (parse accepts NUMBER_LITERAL text by design).
                if re.fullmatch(r"0[0-9]+", part):
                    issues.append(
                        IRValidationIssue(
                            code="reference.index_leading_zero",
                            message=f"Non-canonical ordinal index '{part}' in reference path",
                            path=f"{path}.path[{idx}]",
                        )
                    )
            return

        if isinstance(value, InterpolatedStringIR):
            if not isinstance(value.parts, list):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_interpolation_structure",
                        message="InterpolatedStringIR.parts must be list[str | InterpolationIR]",
                        path=f"{path}.parts",
                    )
                )
                return

            for idx, part in enumerate(value.parts):
                part_path = f"{path}.parts[{idx}]"
                if isinstance(part, str):
                    continue
                if not isinstance(part, InterpolationIR):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_interpolation_structure",
                            message=(
                                "InterpolatedStringIR.parts entries must be str or InterpolationIR"
                            ),
                            path=part_path,
                        )
                    )
                    continue

                if not isinstance(part.format, (str, type(None))):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_interpolation_structure",
                            message="InterpolationIR.format must be string or None",
                            path=f"{part_path}.format",
                        )
                    )

                if (
                    isinstance(part.format, str)
                    and part.format.strip()
                    and isinstance(part.filters, list)
                    and len(part.filters) > 0
                ):
                    issues.append(
                        IRValidationIssue(
                            code="value.interpolation_format_pipe_conflict",
                            message=(
                                "Interpolation cannot define both format and filters; "
                                "choose one style per interpolation"
                            ),
                            path=part_path,
                        )
                    )

                if not isinstance(part.filters, list):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_interpolation_structure",
                            message="InterpolationIR.filters must be list[FilterCallIR]",
                            path=f"{part_path}.filters",
                        )
                    )
                else:
                    for filter_idx, filter_call in enumerate(part.filters):
                        filter_path = f"{part_path}.filters[{filter_idx}]"
                        if not isinstance(filter_call, FilterCallIR):
                            issues.append(
                                IRValidationIssue(
                                    code="value.invalid_interpolation_structure",
                                    message="InterpolationIR.filters entries must be FilterCallIR",
                                    path=filter_path,
                                )
                            )
                            continue

                        if not isinstance(filter_call.name, str) or not filter_call.name.strip():
                            issues.append(
                                IRValidationIssue(
                                    code="value.invalid_interpolation_structure",
                                    message="FilterCallIR.name must be non-empty string",
                                    path=f"{filter_path}.name",
                                )
                            )

                        if not isinstance(filter_call.args, list):
                            issues.append(
                                IRValidationIssue(
                                    code="value.invalid_interpolation_structure",
                                    message="FilterCallIR.args must be list[ValueIR]",
                                    path=f"{filter_path}.args",
                                )
                            )
                        else:
                            for arg_idx, arg in enumerate(filter_call.args):
                                if not isinstance(arg, ValueIR):
                                    issues.append(
                                        IRValidationIssue(
                                            code="value.invalid_interpolation_structure",
                                            message="FilterCallIR.args entries must be ValueIR",
                                            path=f"{filter_path}.args[{arg_idx}]",
                                        )
                                    )

                self._validate_value_ir(issues, f"{part_path}.reference", part.reference)
            return

        if isinstance(value, HeredocIR):
            if not isinstance(value.tag, (str, type(None))):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="HeredocIR.tag must be string or None",
                        path=f"{path}.tag",
                    )
                )
            if not isinstance(value.raw, bool):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="HeredocIR.raw must be bool",
                        path=f"{path}.raw",
                    )
                )
            if not isinstance(value.terminator, str):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="HeredocIR.terminator must be string",
                        path=f"{path}.terminator",
                    )
                )
            if not isinstance(value.content, str):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="HeredocIR.content must be string",
                        path=f"{path}.content",
                    )
                )
            if value.interpolations is not None:
                if not isinstance(value.interpolations, list):
                    issues.append(
                        IRValidationIssue(
                            code="value.invalid_interpolation_structure",
                            message="HeredocIR.interpolations must be list[ReferenceIR] or None",
                            path=f"{path}.interpolations",
                        )
                    )
                else:
                    for idx, ref in enumerate(value.interpolations):
                        self._validate_value_ir(
                            issues,
                            f"{path}.interpolations[{idx}]",
                            ref,
                        )
            return

        issues.append(
            IRValidationIssue(
                code="value.invalid_type",
                message=f"Unsupported ValueIR type: {type(value).__name__}",
                path=path,
            )
        )

    def _is_valid_value_ir(self, value: object) -> bool:
        probe_issues: list[IRValidationIssue] = []
        self._validate_value_ir(probe_issues, "value", value)
        return not probe_issues

    def _validate_value_mapping(
        self,
        issues: list[IRValidationIssue],
        path: str,
        mapping: object,
    ):
        if not isinstance(mapping, dict):
            return
        for key, value in mapping.items():
            if not isinstance(key, str):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="Value map keys must be strings",
                        path=path,
                    )
                )
                continue
            self._validate_value_ir(issues, f"{path}[{key}]", value)

    def _validate_scalar_mapping(
        self,
        issues: list[IRValidationIssue],
        path: str,
        mapping: object,
    ):
        if not isinstance(mapping, dict):
            issues.append(
                IRValidationIssue(
                    code="value.invalid_type",
                    message="Expected dict[str, ScalarIR]",
                    path=path,
                )
            )
            return
        for key, value in mapping.items():
            if not isinstance(key, str):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="Value map keys must be strings",
                        path=path,
                    )
                )
                continue
            if not isinstance(value, ScalarIR):
                issues.append(
                    IRValidationIssue(
                        code="value.invalid_type",
                        message="Expected scalar ValueIR",
                        path=f"{path}[{key}]",
                    )
                )
                continue
            self._validate_value_ir(issues, f"{path}[{key}]", value)

    def _validate_scena_resource_categories(
        self,
        issues: list[IRValidationIssue],
        path: str,
        categories: object,
    ):
        if not isinstance(categories, dict):
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_type",
                    message="resources.categories must be a dict[str, ResourceCategoryIR]",
                    path=path,
                )
            )
            return
        for category_name, category in categories.items():
            category_path = f"{path}[{category_name}]"
            if not isinstance(category_name, str):
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_type",
                        message="resource category names must be strings",
                        path=path,
                    )
                )
                continue
            if not isinstance(category, ResourceCategoryIR):
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_type",
                        message="resource categories must be ResourceCategoryIR",
                        path=category_path,
                    )
                )
                continue
            if not isinstance(category.name, str) or not category.name.strip():
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_type",
                        message="ResourceCategoryIR.name must be a non-empty string",
                        path=f"{category_path}.name",
                    )
                )
            self._validate_scena_resource_entries(
                issues,
                f"{category_path}.entries",
                category.entries,
            )
            self._validate_scena_known_resource_category(
                issues,
                category.name,
                f"{category_path}.entries",
                category.entries,
            )

    def _validate_scena_resource_entries(
        self,
        issues: list[IRValidationIssue],
        path: str,
        entries: object,
    ):
        if not isinstance(entries, dict):
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_type",
                    message="resource category entries must be a dict[str, ScalarIR]",
                    path=path,
                )
            )
            return

        for key, value in entries.items():
            if not isinstance(key, str):
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_type",
                        message="resource entry keys must be strings",
                        path=path,
                    )
                )
                continue
            if not isinstance(value, ScalarIR):
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_type",
                        message="resource entry values must be scalar",
                        path=f"{path}[{key}]",
                    )
                )
                continue
            self._validate_value_ir(issues, f"{path}[{key}]", value)

    def _numeric_int(self, value: ScalarIR, path: str) -> int | None:
        if not isinstance(value, NumberIR) or not isinstance(value.value, int):
            return None
        return value.value

    def _scalar_string(self, value: ScalarIR) -> str | None:
        if not isinstance(value, StringIR):
            return None
        return value.value

    def _check_integer_min(
        self,
        issues: list[IRValidationIssue],
        path: str,
        value: ScalarIR | None,
        *,
        min_value: int,
    ):
        if value is None:
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message=f"Missing required numeric field (min {min_value})",
                    path=path,
                )
            )
            return
        number = self._numeric_int(value, path)
        if number is None:
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message="Expected integer value",
                    path=path,
                )
            )
            return
        if number < min_value:
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message=f"Value must be >= {min_value}",
                    path=path,
                )
            )

    def _check_string_pattern(
        self,
        issues: list[IRValidationIssue],
        path: str,
        value: ScalarIR | None,
        *,
        pattern: re.Pattern[str],
        label: str,
    ):
        if value is None:
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message=f"Missing required {label}",
                    path=path,
                )
            )
            return
        raw = self._scalar_string(value)
        if raw is None:
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message=f"Expected string {label}",
                    path=path,
                )
            )
            return
        if not pattern.match(raw):
            issues.append(
                IRValidationIssue(
                    code="scena.resources.invalid_value",
                    message=f"Invalid {label}: {raw}",
                    path=path,
                )
            )

    def _validate_scena_known_resource_category(
        self,
        issues: list[IRValidationIssue],
        category_name: str,
        path: str,
        entries: object,
    ):
        if not isinstance(entries, dict):
            return

        if category_name.startswith("custom."):
            # custom.* accepts scalar-only values without semantic constraints.
            return

        if category_name == "compute":
            self._check_integer_min(issues, f"{path}[cores]", entries.get("cores"), min_value=1)
            self._check_integer_min(issues, f"{path}[threads]", entries.get("threads"), min_value=1)
            return

        if category_name == "memory":
            self._check_string_pattern(
                issues,
                f"{path}[limit]",
                entries.get("limit"),
                pattern=self._SIZE_RE,
                label="memory size",
            )
            return

        if category_name == "gpu":
            self._check_integer_min(issues, f"{path}[count]", entries.get("count"), min_value=0)
            self._check_string_pattern(
                issues,
                f"{path}[memory]",
                entries.get("memory"),
                pattern=self._SIZE_RE,
                label="memory size",
            )
            capability = entries.get("capability")
            if capability is None or self._scalar_string(capability) is None:
                issues.append(
                    IRValidationIssue(
                        code="scena.resources.invalid_value",
                        message="gpu.capability must be a string",
                        path=f"{path}[capability]",
                    )
                )
            return

        if category_name == "npu":
            self._check_integer_min(issues, f"{path}[count]", entries.get("count"), min_value=0)
            self._check_string_pattern(
                issues,
                f"{path}[memory]",
                entries.get("memory"),
                pattern=self._SIZE_RE,
                label="memory size",
            )
            return

        if category_name == "network":
            self._check_string_pattern(
                issues,
                f"{path}[bandwidth]",
                entries.get("bandwidth"),
                pattern=self._BANDWIDTH_RE,
                label="bandwidth",
            )
            self._check_string_pattern(
                issues,
                f"{path}[latency]",
                entries.get("latency"),
                pattern=self._DURATION_RE,
                label="duration",
            )
            return

        if category_name == "tokens":
            self._check_integer_min(
                issues,
                f"{path}[max_per_request]",
                entries.get("max_per_request"),
                min_value=0,
            )
            self._check_integer_min(
                issues,
                f"{path}[max_per_minute]",
                entries.get("max_per_minute"),
                min_value=0,
            )
            return

        if category_name == "concurrency":
            self._check_integer_min(
                issues,
                f"{path}[max_parallel]",
                entries.get("max_parallel"),
                min_value=1,
            )
            return

        if category_name == "time":
            self._check_string_pattern(
                issues,
                f"{path}[timeout]",
                entries.get("timeout"),
                pattern=self._DURATION_RE,
                label="duration",
            )

    def _validate_scena_config_map(
        self,
        issues: list[IRValidationIssue],
        path: str,
        mapping: object,
    ):
        if not isinstance(mapping, dict):
            issues.append(
                IRValidationIssue(
                    code=f"{path}.invalid_type",
                    message="Block must be a dict",
                    path=path,
                )
            )
            return

        def visit_map(base_path: str, current: dict[str, ValueIR]):
            for key, value in current.items():
                key_path = f"{base_path}[{key}]"
                if not isinstance(key, str) or not self._is_valid_identifier(key):
                    issues.append(
                        IRValidationIssue(
                            code=f"{path}.invalid_key",
                            message="Keys must be valid identifiers",
                            path=key_path,
                        )
                    )
                    continue
                if isinstance(value, (StringIR, NumberIR, BooleanIR, NullIR)):
                    continue
                if isinstance(value, MapIR):
                    visit_map(key_path, value.entries)
                    continue
                issues.append(
                    IRValidationIssue(
                        code=f"{path}.invalid_value",
                        message="Values must be scalar or object (arrays not allowed)",
                        path=key_path,
                    )
                )

        visit_map(path, mapping)

    def _validate_scena_ingress_entries(
        self,
        issues: list[IRValidationIssue],
        path: str,
        entries: object,
    ):
        if not isinstance(entries, dict):
            issues.append(
                IRValidationIssue(
                    code="scena.ingress.invalid_type",
                    message="ingress.entries must be a dict[str, IngressEntryIR]",
                    path=path,
                )
            )
            return
        seen_entry_names: set[str] = set()
        for entry_name, entry in entries.items():
            entry_path = f"{path}[{entry_name}]"
            if not isinstance(entry_name, str):
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_type",
                        message="ingress entry names must be strings",
                        path=path,
                    )
                )
                continue
            if not isinstance(entry, IngressEntryIR):
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_type",
                        message="ingress entries must be IngressEntryIR",
                        path=entry_path,
                    )
                )
                continue
            if not isinstance(entry.name, str) or not entry.name.strip():
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_type",
                        message="IngressEntryIR.name must be a non-empty string",
                        path=f"{entry_path}.name",
                    )
                )
            elif entry.name in seen_entry_names:
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.duplicate_name",
                        message=f"Duplicate ingress entry name: {entry.name}",
                        path=f"{entry_path}.name",
                    )
                )
            else:
                seen_entry_names.add(entry.name)
            if entry.name != entry_name:
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_entry",
                        message="ingress entry key must match IngressEntryIR.name",
                        path=f"{entry_path}.name",
                    )
                )
            self._validate_scena_ingress_fields(issues, f"{entry_path}.fields", entry.fields)

            entrypoint = entry.fields.get("entrypoint")
            if not isinstance(entrypoint, StringIR) or not entrypoint.value.strip():
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.missing_required",
                        message="ingress entry requires 'entrypoint' string",
                        path=f"{entry_path}.fields[entrypoint]",
                    )
                )

            exposure = entry.fields.get("exposure")
            if not isinstance(exposure, StringIR):
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.missing_required",
                        message="ingress entry requires 'exposure' string",
                        path=f"{entry_path}.fields[exposure]",
                    )
                )
            elif exposure.value not in self._EXPOSURE_VALUES:
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_exposure",
                        message="exposure must be one of: public, internal, admin",
                        path=f"{entry_path}.fields[exposure]",
                    )
                )

    def _validate_scena_ingress_fields(
        self,
        issues: list[IRValidationIssue],
        path: str,
        fields: object,
    ):
        if not isinstance(fields, dict):
            issues.append(
                IRValidationIssue(
                    code="scena.ingress.invalid_type",
                    message="ingress entry fields must be dict[str, ScalarIR]",
                    path=path,
                )
            )
            return

        for key, value in fields.items():
            if not isinstance(key, str):
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_type",
                        message="ingress field names must be strings",
                        path=path,
                    )
                )
                continue
            if not isinstance(value, ScalarIR):
                issues.append(
                    IRValidationIssue(
                        code="scena.ingress.invalid_type",
                        message="ingress field values must be scalar",
                        path=f"{path}[{key}]",
                    )
                )
                continue
            self._validate_value_ir(issues, f"{path}[{key}]", value)

    def _normalize_artifact_pattern(self, value: str) -> str:
        return value.strip()

    def _artifact_pattern_is_valid(self, pattern: str) -> bool:
        token = r"[A-Za-z_][A-Za-z0-9_]*|\*"
        body = rf"{token}(?:\.{token})*"
        version = r"(?:@[~^]?[0-9]+(?:\.[0-9]+)*)?"
        return bool(re.match(rf"^{body}{version}$", pattern))

    def _artifact_pattern_matches(self, wildcard: str, candidate: str) -> bool:
        wildcard_norm = self._normalize_artifact_pattern(wildcard)
        candidate_norm = self._normalize_artifact_pattern(candidate)
        regex = "^" + re.escape(wildcard_norm).replace(r"\*", ".*") + "$"
        return bool(re.match(regex, candidate_norm))

    def _validate_allow_deny_conflicts(
        self,
        issues: list[IRValidationIssue],
        allow_patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
        deny_patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]],
    ):
        def flatten(patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]]) -> dict[str, list[str]]:
            out: dict[str, list[str]] = {}
            for kind, value in patterns.items():
                if isinstance(value, ArtifactPatternIR):
                    out.setdefault(kind, []).append(value.pattern)
                elif isinstance(value, list):
                    for item in value:
                        if isinstance(item, ArtifactPatternIR):
                            out.setdefault(kind, []).append(item.pattern)
            return out

        allow_flat = flatten(allow_patterns)
        deny_flat = flatten(deny_patterns)

        for kind, allow_values in allow_flat.items():
            deny_values = deny_flat.get(kind, [])
            for allow_value in allow_values:
                for deny_value in deny_values:
                    if allow_value == deny_value:
                        issues.append(
                            IRValidationIssue(
                                code="scena.artifact_filter.contradiction",
                                message=f"allow and deny contain the same pattern for '{kind}': {allow_value}",
                                path=f"allow[{kind}]",
                            )
                        )
                        continue
                    if self._artifact_pattern_matches(deny_value, allow_value):
                        issues.append(
                            IRValidationIssue(
                                code="scena.artifact_filter.contradiction",
                                message=f"deny pattern '{deny_value}' overrides allow pattern '{allow_value}' for '{kind}'",
                                path=f"deny[{kind}]",
                            )
                        )
                        continue
                    if self._artifact_pattern_matches(allow_value, deny_value):
                        issues.append(
                            IRValidationIssue(
                                code="scena.artifact_filter.contradiction",
                                message=f"deny pattern '{deny_value}' contradicts allow pattern '{allow_value}' for '{kind}'",
                                path=f"deny[{kind}]",
                            )
                        )

    def _validate_hook_ir(
        self,
        issues: list[IRValidationIssue],
        path: str,
        hook: object,
    ):
        if not isinstance(hook, HookIR):
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="Hook must be HookIR",
                    path=path,
                )
            )
            return

        if not isinstance(hook.name, str) or not hook.name.strip():
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="HookIR.name must be a non-empty string",
                    path=f"{path}.name",
                )
            )

        if not isinstance(hook.body, dict):
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="HookIR.body must be dict[str, ValueIR]",
                    path=f"{path}.body",
                )
            )
            return

        self._validate_value_mapping(issues, f"{path}.body", hook.body)

    def _validate_signal_ir(
        self,
        issues: list[IRValidationIssue],
        path: str,
        signal: object,
    ):
        if not isinstance(signal, SignalIR):
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="Signal must be SignalIR",
                    path=path,
                )
            )
            return

        if not isinstance(signal.name, str) or not signal.name.strip():
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="SignalIR.name must be a non-empty string",
                    path=f"{path}.name",
                )
            )

        if not isinstance(signal.description, str):
            issues.append(
                IRValidationIssue(
                    code="ir.hook_signal.invalid_structure",
                    message="SignalIR.description must be a string",
                    path=f"{path}.description",
                )
            )

    def _validate_file_value_ir(self, issues: list[IRValidationIssue], file_ir: ChordFileIR):
        for key, persona_ir in file_ir.personas.items():
            if isinstance(persona_ir, PersonaIR):
                self._validate_value_mapping(
                    issues, f"file.personas[{key}].cognition", persona_ir.cognition
                )
                self._validate_value_mapping(
                    issues, f"file.personas[{key}].config", persona_ir.config
                )

        for key, cluster_ir in file_ir.clusters.items():
            if isinstance(cluster_ir, ClusterIR):
                self._validate_value_mapping(
                    issues, f"file.clusters[{key}].cognition", cluster_ir.cognition
                )
                self._validate_value_mapping(
                    issues, f"file.clusters[{key}].config", cluster_ir.config
                )

        for key, expansion_ir in file_ir.expansions.items():
            if isinstance(expansion_ir, ExpansionIR):
                self._validate_value_mapping(
                    issues,
                    f"file.expansions[{key}].fields",
                    expansion_ir.fields,
                )

        for key, assembly_ir in file_ir.assemblies.items():
            if not isinstance(assembly_ir, AssemblyIR):
                continue

            self._validate_value_mapping(
                issues, f"file.assemblies[{key}].inputs", assembly_ir.inputs
            )
            self._validate_value_mapping(
                issues, f"file.assemblies[{key}].outputs", assembly_ir.outputs
            )
            self._validate_value_mapping(
                issues, f"file.assemblies[{key}].memory", assembly_ir.memory
            )
            self._validate_value_mapping(
                issues, f"file.assemblies[{key}].metadata", assembly_ir.metadata
            )

            for idx, override in enumerate(assembly_ir.overrides):
                if isinstance(override, OverrideIR):
                    self._validate_value_mapping(
                        issues,
                        f"file.assemblies[{key}].overrides[{idx}].fields",
                        override.fields,
                    )

            for hook_name, hook in assembly_ir.hooks.items():
                if not isinstance(hook_name, str):
                    issues.append(
                        IRValidationIssue(
                            code="ir.hook_signal.invalid_structure",
                            message="Assembly hook keys must be strings",
                            path=f"file.assemblies[{key}].hooks",
                        )
                    )
                    continue
                self._validate_hook_ir(
                    issues,
                    f"file.assemblies[{key}].hooks[{hook_name}]",
                    hook,
                )

            for signal_name, signal in assembly_ir.signals.items():
                if not isinstance(signal_name, str):
                    issues.append(
                        IRValidationIssue(
                            code="ir.hook_signal.invalid_structure",
                            message="Assembly signal keys must be strings",
                            path=f"file.assemblies[{key}].signals",
                        )
                    )
                    continue
                self._validate_signal_ir(
                    issues,
                    f"file.assemblies[{key}].signals[{signal_name}]",
                    signal,
                )

            for node_key, node in assembly_ir.nodes.items():
                if not isinstance(node_key, str) or not isinstance(node, NodeIR):
                    continue
                node_base = f"file.assemblies[{key}].nodes[{node_key}]"
                self._validate_value_mapping(issues, f"{node_base}.args", node.args)
                self._validate_value_mapping(issues, f"{node_base}.routing", node.routing)
                self._validate_value_mapping(
                    issues, f"{node_base}.providers", node.providers
                )
                self._validate_value_mapping(issues, f"{node_base}.models", node.models)
                self._validate_value_mapping(
                    issues, f"{node_base}.execution", node.execution
                )
                self._validate_value_mapping(issues, f"{node_base}.memory", node.memory)

                if isinstance(node.generic_blocks, dict):
                    for block_name, block in node.generic_blocks.items():
                        if not isinstance(block_name, str):
                            continue
                        self._validate_value_mapping(
                            issues,
                            f"{node_base}.generic_blocks[{block_name}]",
                            block,
                        )

                if isinstance(node.hooks, dict):
                    for hook_name, hook in node.hooks.items():
                        if not isinstance(hook_name, str):
                            issues.append(
                                IRValidationIssue(
                                    code="ir.hook_signal.invalid_structure",
                                    message="Node hook keys must be strings",
                                    path=f"{node_base}.hooks",
                                )
                            )
                            continue
                        self._validate_hook_ir(
                            issues,
                            f"{node_base}.hooks[{hook_name}]",
                            hook,
                        )

                if isinstance(node.signals, dict):
                    for signal_name, signal in node.signals.items():
                        if not isinstance(signal_name, str):
                            issues.append(
                                IRValidationIssue(
                                    code="ir.hook_signal.invalid_structure",
                                    message="Node signal keys must be strings",
                                    path=f"{node_base}.signals",
                                )
                            )
                            continue
                        self._validate_signal_ir(
                            issues,
                            f"{node_base}.signals[{signal_name}]",
                            signal,
                        )

            if isinstance(assembly_ir.graph, GraphIR):
                for idx, directive in enumerate(assembly_ir.graph.directives):
                    if not isinstance(directive, GraphDirectiveIR):
                        continue
                    if directive.reference is not None:
                        self._validate_value_ir(
                            issues,
                            f"file.assemblies[{key}].graph.directives[{idx}].reference",
                            directive.reference,
                        )
                    self._validate_value_mapping(
                        issues,
                        f"file.assemblies[{key}].graph.directives[{idx}].params",
                        directive.params,
                    )

        for key, scena_ir in file_ir.scenas.items():
            if not isinstance(scena_ir, ScenaIR):
                continue

            self._validate_scena_resource_categories(
                issues, f"file.scenas[{key}].resources", scena_ir.resources.categories
            )
            self._validate_value_mapping(
                issues, f"file.scenas[{key}].providers", scena_ir.providers.values
            )
            self._validate_value_mapping(
                issues, f"file.scenas[{key}].memory", scena_ir.memory.values
            )
            self._validate_value_mapping(
                issues, f"file.scenas[{key}].safety", scena_ir.safety.values
            )
            self._validate_scena_ingress_entries(
                issues, f"file.scenas[{key}].ingress", scena_ir.ingress.entries
            )
            self._validate_scena_artifact_filter_patterns(issues, "allow", scena_ir.allow.patterns)
            self._validate_scena_artifact_filter_patterns(issues, "deny", scena_ir.deny.patterns)
            self._validate_scalar_mapping(
                issues, f"file.scenas[{key}].registry", scena_ir.registry.entries
            )
            self._validate_value_mapping(
                issues, f"file.scenas[{key}].metadata", scena_ir.metadata.values
            )

    def _validate_scena_artifact_filter_patterns(
        self,
        issues: list[IRValidationIssue],
        block_name: str,
        patterns: object,
    ):
        if not isinstance(patterns, dict):
            issues.append(
                IRValidationIssue(
                    code=f"scena.{block_name}.invalid_pattern",
                    message=f"{block_name}.patterns must be a dict[str, ArtifactPatternIR|list[ArtifactPatternIR]]",
                    path=block_name,
                )
            )
            return

        for key, value in patterns.items():
            path = f"{block_name}[{key}]"
            if isinstance(value, ArtifactPatternIR):
                candidates = [value]
            elif isinstance(value, list):
                candidates = value
            else:
                issues.append(
                    IRValidationIssue(
                        code=f"scena.{block_name}.invalid_pattern",
                        message=f"{block_name}.{key} must be an ArtifactPatternIR or list[ArtifactPatternIR]",
                        path=path,
                    )
                )
                continue

            seen_patterns: set[str] = set()

            for idx, item in enumerate(candidates):
                item_path = f"{path}[{idx}]" if isinstance(value, list) else path
                if not isinstance(item, ArtifactPatternIR):
                    issues.append(
                        IRValidationIssue(
                            code=f"scena.{block_name}.invalid_pattern",
                            message=f"{block_name}.{key} entries must be ArtifactPatternIR",
                            path=item_path,
                        )
                    )
                    continue
                if not isinstance(item.pattern, str) or not item.pattern.strip():
                    issues.append(
                        IRValidationIssue(
                            code=f"scena.{block_name}.invalid_pattern",
                            message=f"{block_name}.{key} pattern must be a non-empty string",
                            path=f"{item_path}.pattern",
                        )
                    )
                    continue
                normalized = self._normalize_artifact_pattern(item.pattern)
                if not self._artifact_pattern_is_valid(normalized):
                    issues.append(
                        IRValidationIssue(
                            code=f"scena.{block_name}.invalid_pattern",
                            message=(
                                "Invalid artifact pattern syntax; expected exact name, "
                                "wildcard, or version-constrained form"
                            ),
                            path=f"{item_path}.pattern",
                        )
                    )
                    continue

                if normalized in seen_patterns:
                    issues.append(
                        IRValidationIssue(
                            code=f"scena.{block_name}.duplicate_pattern",
                            message=(
                                f"Duplicate {block_name} pattern for '{key}': {normalized}"
                            ),
                            path=f"{item_path}.pattern",
                        )
                    )
                    continue

                seen_patterns.add(normalized)

    def _validate_scena_registry_paths(
        self,
        issues: list[IRValidationIssue],
        entries: object,
    ):
        if not isinstance(entries, dict):
            return

        for key, value in entries.items():
            path = f"registry[{key}]"
            if not isinstance(key, str) or not self._is_valid_identifier(key):
                issues.append(
                    IRValidationIssue(
                        code="scena.registry.invalid_key",
                        message="Registry entry keys must be valid identifiers",
                        path=path,
                    )
                )
                continue

            if not isinstance(value, StringIR) or not value.value.strip():
                issues.append(
                    IRValidationIssue(
                        code="scena.registry.invalid_path",
                        message="Registry entries must be non-empty path strings",
                        path=path,
                    )
                )
                continue

            raw_path = value.value.strip()
            if (
                raw_path.startswith("/")
                or raw_path.startswith("\\")
                or ".." in raw_path
                or "//" in raw_path
                or raw_path.endswith("/")
            ):
                issues.append(
                    IRValidationIssue(
                        code="scena.registry.invalid_path",
                        message=f"Invalid registry overlay path: {raw_path}",
                        path=path,
                    )
                )

    def _validate_scena_in_file(
        self,
        issues: list[IRValidationIssue],
        scena_key: str,
        scena_ir: ScenaIR,
        known_chorus_keys: set[str],
    ):
        base = f"file.scenas[{scena_key}]"
        if not isinstance(scena_ir.run, RunChorusIR):
            issues.append(
                IRValidationIssue(
                    code="scena.run.invalid_type",
                    message="run must be RunChorusIR",
                    path=f"{base}.run",
                )
            )
            return

        if not isinstance(scena_ir.run.name, str) or not self._is_valid_identifier(scena_ir.run.name):
            issues.append(
                IRValidationIssue(
                    code="scena.run.invalid_name",
                    message="scena.run.name must be a valid identifier",
                    path=f"{base}.run.name",
                )
            )
        if not isinstance(scena_ir.run.version, str) or not self._VERSION_RE.match(scena_ir.run.version):
            issues.append(
                IRValidationIssue(
                    code="scena.run.invalid_version",
                    message="scena.run.version must be a valid version string",
                    path=f"{base}.run.version",
                )
            )
            return

        chorus_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        if chorus_key not in known_chorus_keys:
            issues.append(
                IRValidationIssue(
                    code="scena.run.unknown_chorus",
                    message=f"scena.run.chorus references unknown chorus: {chorus_key}",
                    path=f"{base}.run[chorus]",
                )
            )

    def validate_scena(self, scena_ir: ScenaIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(scena_ir, ScenaIR):
            issues.append(
                IRValidationIssue(
                    code="scena.invalid_type",
                    message="Expected ScenaIR",
                    path="scena",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(scena_ir.name, str) or not scena_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="scena.name.invalid",
                    message="scena name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(scena_ir.version, str) or not scena_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="scena.version.invalid",
                    message="scena version must be a non-empty string",
                    path="version",
                )
            )

        block_types = [
            ("resources", scena_ir.resources, ResourcesIR),
            ("providers", scena_ir.providers, ProviderConfigIR),
            ("memory", scena_ir.memory, MemoryConfigIR),
            ("safety", scena_ir.safety, SafetyConfigIR),
            ("ingress", scena_ir.ingress, IngressIR),
            ("allow", scena_ir.allow, AllowIR),
            ("deny", scena_ir.deny, DenyIR),
            ("registry", scena_ir.registry, RegistryOverlayIR),
            ("run", scena_ir.run, RunChorusIR),
            ("metadata", scena_ir.metadata, MetadataIR),
        ]
        for block_name, block_value, block_type in block_types:
            if not isinstance(block_value, block_type):
                issues.append(
                    IRValidationIssue(
                        code=f"scena.{block_name}.invalid_type",
                        message=f"{block_name} must be {block_type.__name__}",
                        path=block_name,
                    )
                )
                continue

        self._validate_scena_resource_categories(issues, "resources", scena_ir.resources.categories)
        self._validate_scena_config_map(issues, "scena.providers", scena_ir.providers.values)
        self._validate_scena_config_map(issues, "scena.memory", scena_ir.memory.values)
        self._validate_scena_config_map(issues, "scena.safety", scena_ir.safety.values)
        self._validate_scena_ingress_entries(issues, "ingress", scena_ir.ingress.entries)
        self._validate_scena_artifact_filter_patterns(issues, "allow", scena_ir.allow.patterns)
        self._validate_scena_artifact_filter_patterns(issues, "deny", scena_ir.deny.patterns)
        self._validate_allow_deny_conflicts(issues, scena_ir.allow.patterns, scena_ir.deny.patterns)
        self._validate_scalar_mapping(issues, "registry.entries", scena_ir.registry.entries)
        self._validate_scena_registry_paths(issues, scena_ir.registry.entries)
        self._validate_value_mapping(issues, "metadata", scena_ir.metadata.values)

        if isinstance(scena_ir.run, RunChorusIR):
            if not isinstance(scena_ir.run.name, str) or not self._is_valid_identifier(scena_ir.run.name):
                issues.append(
                    IRValidationIssue(
                        code="scena.run.invalid_name",
                        message="scena.run.name must be a valid identifier",
                        path="run.name",
                    )
                )
            if not isinstance(scena_ir.run.version, str) or not self._VERSION_RE.match(scena_ir.run.version):
                issues.append(
                    IRValidationIssue(
                        code="scena.run.invalid_version",
                        message="scena.run.version must be a valid version string",
                        path="run.version",
                    )
                )

        if not isinstance(scena_ir.uses, list):
            issues.append(
                IRValidationIssue(
                    code="scena.uses.invalid_type",
                    message="uses must be a list",
                    path="uses",
                )
            )
        else:
            seen_use_aliases: set[str] = set()
            for idx, dep in enumerate(scena_ir.uses):
                path = f"uses[{idx}]"
                if not isinstance(dep, DependencyIR):
                    issues.append(
                        IRValidationIssue(
                            code="scena.uses.invalid_type",
                            message="uses must contain DependencyIR entries",
                            path=path,
                        )
                    )
                    continue
                if dep.alias in seen_use_aliases:
                    issues.append(
                        IRValidationIssue(
                            code="scena.uses.duplicate_name",
                            message=f"Duplicate scena dependency alias: {dep.alias}",
                            path=f"{path}.alias",
                        )
                    )
                else:
                    seen_use_aliases.add(dep.alias)

        self._validate_stage_member_aliases(issues, scena_ir)
        self._validate_stage_binding_decls(issues, scena_ir)
        self._validate_stage_if_statements(issues, scena_ir)
        self._validate_stage_foreach_blocks(issues, scena_ir)
        self._validate_stage_error_stage_structure(issues, scena_ir)

        if issues:
            error_cls = self._error_type_for_issues(issues)
            raise error_cls(issues)

    def _validate_stage_binding_decls(
        self,
        issues: list[IRValidationIssue],
        scena_ir: ScenaIR,
    ):
        """WS6-D D2-L3 (COMMISSION-02 §8): static binding-decl validation.

        Validates the constructed StageIR.binding_decls carriage with the
        SAME semantics as the builder's fail-closed static contract — single
        source of truth via the chord.ir.builder D2-L3 helpers. Checks name
        emptiness, reserved-root collisions, the reserved ``__`` prefix,
        duplicate declarations, operand-dict shapes (including non-finite
        numeric literals) and reference classification in source order (WS-3
        root references may carry index segments; lexical references reject
        index segments and forward references — cycles manifest as forward
        references under source-order evaluation). The builder is the
        fail-closed path in the main pipeline; this validator is the
        chord_sanity / minor-to-major surface.
        """
        if not isinstance(scena_ir.stages, dict):
            return
        for stage_key, stage in scena_ir.stages.items():
            declarations = list(getattr(stage, "binding_decls", None) or [])
            if not declarations:
                continue
            stage_name = str(getattr(stage, "name", "") or stage_key)
            declared: set[str] = set()
            first_seen: dict[str, int] = {}
            for idx, decl in enumerate(declarations):
                if not isinstance(decl, BindingDeclIR):
                    issues.append(
                        IRValidationIssue(
                            code="binding.decl_invalid",
                            message=(
                                f"Stage '{stage_name}' binding declaration {idx} must "
                                f"be a BindingDeclIR, got {type(decl).__name__}"
                            ),
                            path=f"scena.stages[{stage_key}].binding_decls[{idx}]",
                        )
                    )
                    continue
                base = f"scena.stages[{stage_key}].binding_decls[{idx}]"
                name = str(decl.name or "").strip()
                if not name:
                    issues.append(
                        IRValidationIssue(
                            code="binding.name_empty",
                            message=(
                                f"Stage '{stage_name}' carries a lexical binding "
                                "with an empty name"
                            ),
                            path=f"{base}.name",
                        )
                    )
                    continue
                if name.startswith("__"):
                    issues.append(
                        IRValidationIssue(
                            code="binding.prefix_reserved",
                            message=(
                                f"Lexical binding '{name}' in stage '{stage_name}' uses "
                                "the reserved runtime '__' name prefix"
                            ),
                            path=f"{base}.name",
                        )
                    )
                if name in WS3_BINDING_ROOT_NAMES:
                    issues.append(
                        IRValidationIssue(
                            code="binding.root_collision",
                            message=(
                                f"Lexical binding '{name}' in stage '{stage_name}' collides "
                                "with a reserved WS-3 reference root (namespace "
                                "separation, COMMISSION-02 §5.4)"
                            ),
                            path=f"{base}.name",
                        )
                    )
                if name in first_seen:
                    issues.append(
                        IRValidationIssue(
                            code="binding.duplicate",
                            message=(
                                f"Lexical binding '{name}' is declared more than once "
                                f"in stage '{stage_name}' (first declaration at index "
                                f"{first_seen[name]}); bindings are immutable and "
                                "unique per scope"
                            ),
                            path=f"{base}.name",
                        )
                    )
                else:
                    first_seen[name] = idx
                try:
                    _validate_binding_operand_dict(
                        decl.value,
                        binding_name=name,
                        stage_name=stage_name,
                    )
                except ValueError as exc:
                    issues.append(
                        IRValidationIssue(
                            code="binding.operand_invalid",
                            message=str(exc),
                            path=f"{base}.value",
                        )
                    )
                for ref_path, ref_kinds in _iter_reference_operands(decl.value):
                    root = str(ref_path[0])
                    if root in WS3_BINDING_ROOT_NAMES:
                        continue
                    if root not in declared:
                        issues.append(
                            IRValidationIssue(
                                code="binding.forward_reference",
                                message=(
                                    f"Lexical binding '{name}' in stage '{stage_name}' "
                                    f"references '{root}' before its declaration; bindings "
                                    "may only reference earlier lexical declarations or "
                                    "WS-3 roots"
                                ),
                                path=f"{base}.value",
                            )
                        )
                        continue
                    if {"index", "computed_index"} & {str(kind) for kind in ref_kinds}:
                        issues.append(
                            IRValidationIssue(
                                code="binding.lexical_index_segment",
                                message=(
                                    f"Lexical reference '{'.'.join(str(s) for s in ref_path)}' "
                                    f"on binding '{name}' in stage '{stage_name}' carries an "
                                    "index segment; lexical values are typed scalars at "
                                    "D2-L3 and only WS-3 root paths support numeric-segment "
                                    "addressing"
                                ),
                                path=f"{base}.value",
                            )
                        )
                declared.add(name)

    def _validate_stage_if_statements(
        self,
        issues: list[IRValidationIssue],
        scena_ir: ScenaIR,
    ):
        """WS6-D D2-L4 (COMMISSION-02 §§9-11): static conditional validation.

        Validates the constructed StageIR.if_statements carriage with the
        SAME semantics as the builder's fail-closed static contract — single
        source of truth via the chord.ir.builder D2-L4 helpers. Re-validates
        every condition operand dict (closed typed shapes including non-finite
        numeric rejection, IMP-09), re-classifies condition references against
        the bindings visible at each conditional's evaluation point, and walks
        branch statements recursively: binding declarations under branch-scope
        rules (unique per scope, no WS-3-root or ``__`` collisions, earlier
        declarations only), invocation rows admitted as-is, nested conditionals
        validated with branch-declared bindings added to the visible set.
        The builder is the fail-closed path in the main pipeline; this
        validator is the chord_sanity / minor-to-major surface.
        """
        if not isinstance(scena_ir.stages, dict):
            return
        for stage_key, stage in scena_ir.stages.items():
            conditionals = list(getattr(stage, "if_statements", None) or [])
            if not conditionals:
                continue
            stage_name = str(getattr(stage, "name", "") or stage_key)
            stage_bindings = frozenset(
                str(decl.name)
                for decl in (getattr(stage, "binding_decls", None) or [])
                if isinstance(decl, BindingDeclIR) and str(decl.name or "").strip()
            )
            for idx, conditional in enumerate(conditionals):
                self._validate_conditional(
                    issues,
                    conditional,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    conditional_path=f"if[{idx}]",
                    visible_bindings=stage_bindings,
                )

    def _validate_conditional(
        self,
        issues: list[IRValidationIssue],
        conditional: Any,
        *,
        stage_name: str,
        stage_key: Any,
        conditional_path: str,
        visible_bindings: frozenset[str],
    ):
        """Validate one conditional statement and both branch statement lists."""
        base = f"scena.stages[{stage_key}].{conditional_path}"
        if not isinstance(conditional, ConditionalIR):
            issues.append(
                IRValidationIssue(
                    code="conditional.decl_invalid",
                    message=(
                        f"Stage '{stage_name}' conditional '{conditional_path}' must "
                        f"be a ConditionalIR, got {type(conditional).__name__}"
                    ),
                    path=base,
                )
            )
            return
        condition = getattr(conditional, "condition", None)
        try:
            _validate_condition_operand_dict(
                condition,
                stage_name=stage_name,
                conditional_path=conditional_path,
            )
        except ValueError as exc:
            issues.append(
                IRValidationIssue(
                    code="conditional.condition_invalid",
                    message=str(exc),
                    path=f"{base}.condition",
                )
            )
        try:
            _classify_conditional_references(
                condition,
                stage_name=stage_name,
                conditional_path=conditional_path,
                what="condition",
                visible_bindings=visible_bindings,
            )
        except ValueError as exc:
            issues.append(
                IRValidationIssue(
                    code="conditional.reference_unresolved",
                    message=str(exc),
                    path=f"{base}.condition",
                )
            )
        for branch_attr, branch_label in (("then_branch", "then"), ("else_branch", "else")):
            branch = getattr(conditional, branch_attr, None)
            if branch is None:
                continue
            if not isinstance(branch, BranchIR):
                issues.append(
                    IRValidationIssue(
                        code="conditional.branch_invalid",
                        message=(
                            f"Stage '{stage_name}' conditional '{conditional_path}' "
                            f"{branch_label} branch must be a BranchIR, got "
                            f"{type(branch).__name__}"
                        ),
                        path=f"{base}.{branch_label}",
                    )
                )
                continue
            self._validate_branch_statements(
                issues,
                list(getattr(branch, "statements", None) or []),
                stage_name=stage_name,
                stage_key=stage_key,
                conditional_path=f"{conditional_path}.{branch_label}",
                visible_bindings=visible_bindings,
            )

    def _validate_branch_statements(
        self,
        issues: list[IRValidationIssue],
        statements: list[Any],
        *,
        stage_name: str,
        stage_key: Any,
        conditional_path: str,
        visible_bindings: frozenset[str],
    ):
        """Walk one branch's statement list under branch lexical-scope rules."""
        # Branch-scope bindings declared so far (name -> statement index).
        declared: dict[str, int] = {}
        for idx, stmt in enumerate(statements):
            if isinstance(stmt, BindingDeclIR):
                self._validate_branch_binding_decl(
                    issues,
                    stmt,
                    index=idx,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    conditional_path=conditional_path,
                    visible_bindings=visible_bindings,
                    declared=declared,
                )
                name = str(getattr(stmt, "name", "") or "").strip()
                if name:
                    declared[name] = idx
            elif isinstance(stmt, ConditionalIR):
                nested_index = sum(
                    1 for prior in statements[:idx] if isinstance(prior, ConditionalIR)
                )
                self._validate_conditional(
                    issues,
                    stmt,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    conditional_path=f"{conditional_path}.if[{nested_index}]",
                    visible_bindings=frozenset({*visible_bindings, *declared}),
                )
            elif isinstance(stmt, InvocationIR):
                # Invocation rows are validated by the shared invocation
                # machinery at build time; nothing additional here.
                continue
            else:
                issues.append(
                    IRValidationIssue(
                        code="conditional.statement_invalid",
                        message=(
                            f"Stage '{stage_name}' conditional '{conditional_path}' "
                            f"branch carries an unsupported statement of type "
                            f"{type(stmt).__name__}; branch bodies admit only "
                            "bindings, invocations and nested conditionals (LANG-D07)"
                        ),
                        path=f"scena.stages[{stage_key}].{conditional_path}.statements[{idx}]",
                    )
                )

    def _validate_branch_binding_decl(
        self,
        issues: list[IRValidationIssue],
        decl: BindingDeclIR,
        *,
        index: int,
        stage_name: str,
        stage_key: Any,
        conditional_path: str,
        visible_bindings: frozenset[str],
        declared: dict[str, int],
    ):
        """Validate one branch-scope ``let`` binding (branch-scope rules)."""
        base = f"scena.stages[{stage_key}].{conditional_path}.statements[{index}]"
        name = str(getattr(decl, "name", "") or "").strip()
        if not name:
            issues.append(
                IRValidationIssue(
                    code="binding.name_empty",
                    message=(
                        f"Stage '{stage_name}' conditional '{conditional_path}' "
                        "branch carries a lexical binding with an empty name"
                    ),
                    path=f"{base}.name",
                )
            )
            return
        if name.startswith("__"):
            issues.append(
                IRValidationIssue(
                    code="binding.prefix_reserved",
                    message=(
                        f"Lexical binding '{name}' in stage '{stage_name}' "
                        f"conditional '{conditional_path}' branch uses the "
                        "reserved runtime '__' name prefix"
                    ),
                    path=f"{base}.name",
                )
            )
        if name in WS3_BINDING_ROOT_NAMES:
            issues.append(
                IRValidationIssue(
                    code="binding.root_collision",
                    message=(
                        f"Lexical binding '{name}' in stage '{stage_name}' "
                        f"conditional '{conditional_path}' branch collides with "
                        "a reserved WS-3 reference root (namespace separation, "
                        "COMMISSION-02 §5.4)"
                    ),
                    path=f"{base}.name",
                )
            )
        if name in declared:
            issues.append(
                IRValidationIssue(
                    code="binding.duplicate",
                    message=(
                        f"Lexical binding '{name}' is declared more than once in "
                        f"stage '{stage_name}' conditional '{conditional_path}' "
                        f"branch (first declaration at statement index "
                        f"{declared[name]}); bindings are immutable and unique "
                        "per scope"
                    ),
                    path=f"{base}.name",
                )
            )
        value = getattr(decl, "value", None)
        try:
            _validate_binding_operand_dict(
                value,
                binding_name=name,
                stage_name=stage_name,
            )
        except ValueError as exc:
            issues.append(
                IRValidationIssue(
                    code="binding.operand_invalid",
                    message=str(exc),
                    path=f"{base}.value",
                )
            )
        # Reference classification mirrors the builder's branch rules: WS-3
        # roots pass through; visible enclosing-scope bindings and earlier
        # branch-scope declarations pass (index segments rejected on lexical
        # references); everything else is a forward/undeclared reference.
        for ref_path, ref_kinds in _iter_reference_operands(value):
            root = str(ref_path[0])
            if root in WS3_BINDING_ROOT_NAMES:
                continue
            if root in visible_bindings or root in declared:
                if {"index", "computed_index"} & {str(kind) for kind in ref_kinds}:
                    issues.append(
                        IRValidationIssue(
                            code="binding.lexical_index_segment",
                            message=(
                                f"Lexical reference "
                                f"'{'.'.join(str(s) for s in ref_path)}' on binding "
                                f"'{name}' in stage '{stage_name}' conditional "
                                f"'{conditional_path}' branch carries an index "
                                "segment; lexical values are typed scalars and only "
                                "WS-3 root paths support index addressing"
                            ),
                            path=f"{base}.value",
                        )
                    )
                continue
            issues.append(
                IRValidationIssue(
                    code="binding.forward_reference",
                    message=(
                        f"Lexical binding '{name}' in stage '{stage_name}' "
                        f"conditional '{conditional_path}' branch references "
                        f"undeclared name '{root}': not a lexical binding visible "
                        "at this declaration point and not a WS-3 reference root "
                        "(forward references and cyclic lexical dependencies are "
                        "rejected explicitly)"
                    ),
                    path=f"{base}.value",
                )
            )

    # ------------------------------------------------------------------
    # WS-LE LE-M3 (COMMISSION §10-13): static for-each validation.
    # Validates the constructed StageIR.foreach_blocks carriage with the
    # SAME semantics as the builder's fail-closed static contract — single
    # source of truth via the chord.ir.builder LE-M3 helpers. Re-validates
    # every collection operand dict (closed typed shapes including non-finite
    # numeric rejection, IMP-09), re-classifies collection references against
    # the bindings visible at each loop's evaluation point (the current item
    # is NOT visible to its own collection), checks the item/ordinal binding
    # names against the loop-binding rules and walks body statements
    # recursively: binding declarations under loop-scope rules via the shared
    # branch binding validator (define publication inside a loop body is
    # rejected — the builder raises definition.loop_publication_rejected;
    # this surface reports it as foreach.publication_rejected), invocation
    # rows admitted as-is, nested for-each statements validated with
    # body-declared bindings added to the visible set. The builder is the
    # fail-closed path in the main pipeline; this validator is the
    # chord_sanity / minor-to-major surface.
    # ------------------------------------------------------------------

    def _validate_stage_error_stage_structure(
        self,
        issues: list[IRValidationIssue],
        scena_ir: ScenaIR,
    ):
        """WS-LE LE-M4 (Model A' COMMISSION §14, DARK04): an error stage is
        a governed error-disposition boundary, not an execution body. The
        runtime error executor has no invocation loop, so executable
        statements carried on an error stage would be silently ignored
        (silent result loss). Belt-and-braces with the builder gate: the
        main pipeline fails closed at IR construction, and this pass keeps
        hand-constructed ScenaIR surfaces equally loud. Immutable 'let'
        bindings and transitions remain the authorised body content."""
        if not isinstance(scena_ir.stages, dict):
            return
        for stage_key, stage in scena_ir.stages.items():
            if str(getattr(stage, "stage_type", "") or "") != "error":
                continue
            stage_name = str(getattr(stage, "name", "") or stage_key)
            forbidden: list[tuple[str, str]] = []
            if list(getattr(stage, "invocations", None) or []):
                forbidden.append(("invocations", "invocations"))
            if list(getattr(stage, "parallel_actions", None) or []):
                forbidden.append(("parallel_actions", "> parallel invocation rows"))
            if list(getattr(stage, "if_statements", None) or []):
                forbidden.append(("if_statements", "conditional statements"))
            if list(getattr(stage, "foreach_blocks", None) or []):
                forbidden.append(("foreach_blocks", "for-each statements"))
            if list(getattr(stage, "with_blocks", None) or []):
                forbidden.append(("with_blocks", "with-blocks"))
            for field_name, what in forbidden:
                issues.append(
                    IRValidationIssue(
                        code="scena.stage.error_stage_body_disallowed",
                        message=(
                            f"Stage '{stage_name}' is anchored as an error "
                            "stage (Model A', WS-LE LE-M4) and may not carry "
                            f"{what}; an error stage body admits only "
                            "immutable 'let' bindings, error-stage "
                            "configuration and transitions"
                        ),
                        path=f"scena.stages[{stage_key}].{field_name}",
                    )
                )

    def _validate_stage_foreach_blocks(
        self,
        issues: list[IRValidationIssue],
        scena_ir: ScenaIR,
    ):
        """WS-LE LE-M3 (COMMISSION §10-13): static for-each validation."""
        if not isinstance(scena_ir.stages, dict):
            return
        for stage_key, stage in scena_ir.stages.items():
            foreach_blocks = list(getattr(stage, "foreach_blocks", None) or [])
            if not foreach_blocks:
                continue
            stage_name = str(getattr(stage, "name", "") or stage_key)
            stage_bindings = frozenset(
                str(decl.name)
                for decl in (getattr(stage, "binding_decls", None) or [])
                if isinstance(decl, BindingDeclIR) and str(decl.name or "").strip()
            )
            for idx, foreach in enumerate(foreach_blocks):
                self._validate_foreach_statement(
                    issues,
                    foreach,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    foreach_path=f"foreach[{idx}]",
                    visible_bindings=stage_bindings,
                )

    def _validate_foreach_statement(
        self,
        issues: list[IRValidationIssue],
        foreach: Any,
        *,
        stage_name: str,
        stage_key: Any,
        foreach_path: str,
        visible_bindings: frozenset[str],
    ):
        """Validate one for-each statement, its collection operand and body."""
        base = f"scena.stages[{stage_key}].{foreach_path}"
        if not isinstance(foreach, ForEachIR):
            issues.append(
                IRValidationIssue(
                    code="foreach.decl_invalid",
                    message=(
                        f"Stage '{stage_name}' for-each '{foreach_path}' must "
                        f"be a ForEachIR, got {type(foreach).__name__}"
                    ),
                    path=base,
                )
            )
            return
        item_name = str(getattr(foreach, "item_name", "") or "").strip()
        if not item_name:
            issues.append(
                IRValidationIssue(
                    code="foreach.binding_invalid",
                    message=(
                        f"Stage '{stage_name}' for-each '{foreach_path}' "
                        "carries a current-item binding with an empty name"
                    ),
                    path=f"{base}.item_name",
                )
            )
        else:
            self._validate_loop_binding_name_issue(
                issues,
                item_name,
                stage_name=stage_name,
                foreach_path=foreach_path,
                what="current-item",
                path=f"{base}.item_name",
            )
        ordinal_name = getattr(foreach, "ordinal_name", None)
        if ordinal_name is not None:
            ordinal_str = str(ordinal_name or "").strip()
            if not ordinal_str:
                issues.append(
                    IRValidationIssue(
                        code="foreach.binding_invalid",
                        message=(
                            f"Stage '{stage_name}' for-each '{foreach_path}' "
                            "carries an ordinal binding with an empty name"
                        ),
                        path=f"{base}.ordinal_name",
                    )
                )
            else:
                self._validate_loop_binding_name_issue(
                    issues,
                    ordinal_str,
                    stage_name=stage_name,
                    foreach_path=foreach_path,
                    what="ordinal",
                    path=f"{base}.ordinal_name",
                )
                if item_name and ordinal_str == item_name:
                    issues.append(
                        IRValidationIssue(
                            code="foreach.binding_invalid",
                            message=(
                                f"Stage '{stage_name}' for-each '{foreach_path}' "
                                f"binds the current item and the ordinal to the "
                                f"same name '{item_name}'; the two loop bindings "
                                "must be distinct"
                            ),
                            path=f"{base}.ordinal_name",
                        )
                    )
        collection = getattr(foreach, "collection", None)
        if not isinstance(collection, dict):
            issues.append(
                IRValidationIssue(
                    code="foreach.collection_invalid",
                    message=(
                        f"Stage '{stage_name}' for-each '{foreach_path}' must "
                        "carry a typed collection operand, got "
                        f"{type(collection).__name__}"
                    ),
                    path=f"{base}.collection",
                )
            )
        else:
            try:
                _validate_condition_operand_dict(
                    collection,
                    stage_name=stage_name,
                    conditional_path=f"{foreach_path}.collection",
                )
            except ValueError as exc:
                issues.append(
                    IRValidationIssue(
                        code="foreach.collection_invalid",
                        message=str(exc),
                        path=f"{base}.collection",
                    )
                )
            try:
                _classify_conditional_references(
                    collection,
                    stage_name=stage_name,
                    conditional_path=f"{foreach_path}.collection",
                    what="collection",
                    visible_bindings=visible_bindings,
                )
            except ValueError as exc:
                issues.append(
                    IRValidationIssue(
                        code="foreach.collection_reference_unresolved",
                        message=str(exc),
                        path=f"{base}.collection",
                    )
                )
        # Loop-body scope: the enclosing scope plus the immutable
        # per-iteration item (and ordinal) bindings. Empty names contribute
        # nothing (they are already reported above).
        loop_bindings = frozenset(
            {
                *visible_bindings,
                *( (item_name,) if item_name else () ),
                *( (ordinal_name,) if ordinal_name else () ),
            }
        )
        self._validate_foreach_body_statements(
            issues,
            list(getattr(foreach, "body", None) or []),
            stage_name=stage_name,
            stage_key=stage_key,
            foreach_path=foreach_path,
            visible_bindings=loop_bindings,
        )

    def _validate_loop_binding_name_issue(
        self,
        issues: list[IRValidationIssue],
        binding_name: str,
        *,
        stage_name: str,
        foreach_path: str,
        what: str,
        path: str,
    ):
        """Mirror the builder's loop-binding name rules as validator issues."""
        if binding_name in WS3_BINDING_ROOT_NAMES:
            issues.append(
                IRValidationIssue(
                    code="foreach.binding_invalid",
                    message=(
                        f"Stage '{stage_name}' for-each '{foreach_path}' binds "
                        f"the {what} to '{binding_name}', which collides with a "
                        "reserved WS-3 reference root (namespace separation, "
                        "COMMISSION-02 §5.4); loop bindings must not shadow"
                    ),
                    path=path,
                )
            )
        if binding_name.startswith("__"):
            issues.append(
                IRValidationIssue(
                    code="foreach.binding_invalid",
                    message=(
                        f"Stage '{stage_name}' for-each '{foreach_path}' binds "
                        f"the {what} to '{binding_name}', which uses the reserved "
                        "runtime '__' name prefix; reserved runtime channels are "
                        "not author-addressable"
                    ),
                    path=path,
                )
            )

    def _validate_foreach_body_statements(
        self,
        issues: list[IRValidationIssue],
        statements: list[Any],
        *,
        stage_name: str,
        stage_key: Any,
        foreach_path: str,
        visible_bindings: frozenset[str],
    ):
        """Walk one loop body's statement list under loop lexical-scope rules.

        Mirrors the builder's loop-body admission: binding declarations under
        branch-scope rules (define publication rejected first, then the shared
        branch binding validator), invocation rows admitted as-is, nested
        for-each statements validated with body-declared bindings added to
        the visible set. Unsupported statement kinds are reported.
        """
        # Body-scope bindings declared so far (name -> statement index).
        declared: dict[str, int] = {}
        for idx, stmt in enumerate(statements):
            if isinstance(stmt, BindingDeclIR):
                if str(getattr(stmt, "kind", "let") or "let") == "define":
                    issues.append(
                        IRValidationIssue(
                            code="foreach.publication_rejected",
                            message=(
                                f"'define' in stage '{stage_name}' for-each "
                                f"'{foreach_path}' body is not authorised — "
                                "publication is stage-level in the commissioned "
                                "minimum (WS-LE LE-M2/LE-M3; the builder raises "
                                "definition.loop_publication_rejected); use 'let' "
                                "for loop-local bindings or hoist the define to "
                                "the stage body"
                            ),
                            path=(
                                f"scena.stages[{stage_key}].{foreach_path}"
                                f".body.statements[{idx}]"
                            ),
                        )
                    )
                    continue
                self._validate_branch_binding_decl(
                    issues,
                    stmt,
                    index=idx,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    conditional_path=f"{foreach_path}.body",
                    visible_bindings=visible_bindings,
                    declared=declared,
                )
                name = str(getattr(stmt, "name", "") or "").strip()
                if name:
                    declared[name] = idx
            elif isinstance(stmt, ForEachIR):
                nested_index = sum(
                    1 for prior in statements[:idx] if isinstance(prior, ForEachIR)
                )
                self._validate_foreach_statement(
                    issues,
                    stmt,
                    stage_name=stage_name,
                    stage_key=stage_key,
                    foreach_path=f"{foreach_path}.body.foreach[{nested_index}]",
                    visible_bindings=frozenset({*visible_bindings, *declared}),
                )
            elif isinstance(stmt, InvocationIR):
                # Invocation rows are validated by the shared invocation
                # machinery at build time; nothing additional here.
                continue
            else:
                issues.append(
                    IRValidationIssue(
                        code="foreach.body_invalid",
                        message=(
                            f"Stage '{stage_name}' for-each '{foreach_path}' "
                            "body carries an unsupported statement of type "
                            f"{type(stmt).__name__}; loop bodies admit only "
                            "bindings, invocations and nested for-each "
                            "statements (WS-LE LE-M3)"
                        ),
                        path=(
                            f"scena.stages[{stage_key}].{foreach_path}"
                            f".body.statements[{idx}]"
                        ),
                    )
                )

    def _validate_stage_member_aliases(
        self,
        issues: list[IRValidationIssue],
        scena_ir: ScenaIR,
    ):
        """WS6-C: stage-scoped member alias uniqueness and alias/canonical collision.

        Stage-scoped and case-sensitive. Self-aliasing a member to its own
        canonical name is permitted; an alias matching a *different* member's
        canonical name is a fail-closed collision. Scoped to stage member rows
        only (with-block/parallel-action rows carry inert alias carriage).
        """
        if not isinstance(scena_ir.stages, dict):
            return

        for stage_key, stage in scena_ir.stages.items():
            member_rows = [
                (idx, inv)
                for idx, inv in enumerate(stage.invocations)
                if inv.kind in {"persona", "cluster"}
            ]
            canonical_names = {inv.target for _, inv in member_rows}
            seen_aliases: dict[str, str] = {}

            for idx, inv in member_rows:
                if inv.alias is None:
                    continue
                path = f"scena.stages[{stage_key}].invocations[{idx}].alias"
                if inv.alias in seen_aliases:
                    issues.append(
                        IRValidationIssue(
                            code="scena.stage.duplicate_alias",
                            message=(
                                f"Duplicate stage member alias in stage '{stage.name}': {inv.alias} "
                                f"(first member: {seen_aliases[inv.alias]}, duplicate member: {inv.target})"
                            ),
                            path=path,
                        )
                    )
                else:
                    seen_aliases[inv.alias] = inv.target

                if inv.alias != inv.target and inv.alias in canonical_names:
                    issues.append(
                        IRValidationIssue(
                            code="scena.stage.alias_canonical_collision",
                            message=(
                                f"Stage member alias '{inv.alias}' in stage '{stage.name}' collides "
                                "with another member's canonical name"
                            ),
                            path=path,
                        )
                    )

    def _is_valid_identifier(self, value: object) -> bool:
        return isinstance(value, str) and bool(self._IDENTIFIER_RE.match(value))

    def _validate_node_value_block(
        self,
        issues: list[IRValidationIssue],
        path: str,
        block_name: str,
        block: object,
    ):
        if not isinstance(block, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.nodes.invalid_block_type",
                    message=f"Node block '{block_name}' must be dict[str, ValueIR]",
                    path=path,
                )
            )
            return

        for k, v in block.items():
            if not isinstance(k, str) or not self._is_valid_value_ir(v):
                issues.append(
                    IRValidationIssue(
                        code="assembly.nodes.invalid_block_type",
                        message=f"Node block '{block_name}' must contain ValueIR entries",
                        path=f"{path}[{k}]" if isinstance(k, str) else path,
                    )
                )

    def _validate_assembly_nodes_in_file(
        self,
        issues: list[IRValidationIssue],
        assembly_key: str,
        assembly_ir: AssemblyIR,
        known_personas: set[tuple[str, str]],
        known_clusters: set[tuple[str, str]],
    ):
        if not isinstance(assembly_ir.nodes, dict):
            return

        seen_node_ids: set[str] = set()
        use_aliases = {use.alias for use in assembly_ir.uses if isinstance(use, UseIR)}
        known_name_versions = known_personas | known_clusters
        known_block_names = {
            "args",
            "routing",
            "providers",
            "models",
            "execution",
            "memory",
            "hooks",
            "signals",
        }

        for node_key, node in assembly_ir.nodes.items():
            base_path = f"file.assemblies[{assembly_key}].nodes[{node_key}]"

            if not isinstance(node, NodeIR):
                issues.append(
                    IRValidationIssue(
                        code="assembly.nodes.invalid_block_type",
                        message="assembly.nodes must be dict[str, NodeIR]",
                        path=base_path,
                    )
                )
                continue

            if node.id in seen_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.nodes.duplicate_node_id",
                        message=f"Duplicate node ID in assembly: {node.id}",
                        path=f"{base_path}.id",
                    )
                )
            else:
                seen_node_ids.add(node.id)

            using = node.using
            if isinstance(using, str):
                if using not in use_aliases:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.nodes.unknown_using_reference",
                            message=f"Unknown node using alias: {using}",
                            path=f"{base_path}.using",
                        )
                    )
            elif isinstance(using, NameVersionRef):
                if (using.name, using.version) not in known_name_versions:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.nodes.unknown_using_reference",
                            message=(
                                "Unknown node using NameWithVersion reference: "
                                f"{using.name}@{using.version}"
                            ),
                            path=f"{base_path}.using",
                        )
                    )
            else:
                issues.append(
                    IRValidationIssue(
                        code="assembly.nodes.unknown_using_reference",
                        message="Node using must be alias string or NameVersionRef",
                        path=f"{base_path}.using",
                    )
                )

            self._validate_node_value_block(issues, f"{base_path}.args", "args", node.args)
            self._validate_node_value_block(
                issues,
                f"{base_path}.routing",
                "routing",
                node.routing,
            )
            self._validate_node_value_block(
                issues,
                f"{base_path}.providers",
                "providers",
                node.providers,
            )
            self._validate_node_value_block(
                issues,
                f"{base_path}.models",
                "models",
                node.models,
            )
            self._validate_node_value_block(
                issues,
                f"{base_path}.execution",
                "execution",
                node.execution,
            )
            self._validate_node_value_block(
                issues,
                f"{base_path}.memory",
                "memory",
                node.memory,
            )

            if not isinstance(node.generic_blocks, dict):
                issues.append(
                    IRValidationIssue(
                        code="assembly.nodes.invalid_block_type",
                        message="node generic_blocks must be dict[str, dict[str, ValueIR]]",
                        path=f"{base_path}.generic_blocks",
                    )
                )
            else:
                for block_name, block in node.generic_blocks.items():
                    block_path = f"{base_path}.generic_blocks[{block_name}]"
                    if block_name in known_block_names:
                        issues.append(
                            IRValidationIssue(
                                code="assembly.nodes.invalid_block_type",
                                message=(
                                    "generic block collides with known block name: "
                                    f"{block_name}"
                                ),
                                path=block_path,
                            )
                        )
                    self._validate_node_value_block(
                        issues,
                        block_path,
                        f"generic:{block_name}",
                        block,
                    )

    def _validate_assembly_graph_in_file(
        self,
        issues: list[IRValidationIssue],
        assembly_key: str,
        assembly_ir: AssemblyIR,
    ):
        if not isinstance(assembly_ir.graph, GraphIR):
            return

        known_node_ids = {
            node.id
            for node in assembly_ir.nodes.values()
            if isinstance(node, NodeIR) and isinstance(node.id, str)
        }

        for idx, edge in enumerate(assembly_ir.graph.edges):
            path = f"file.assemblies[{assembly_key}].graph.edges[{idx}]"
            if not isinstance(edge, EdgeIR):
                continue

            if edge.source not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.edges.unknown_node",
                        message=f"Unknown node in edge source: {edge.source}",
                        path=f"{path}.source",
                    )
                )

            if edge.target not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.edges.unknown_node",
                        message=f"Unknown node in edge target: {edge.target}",
                        path=f"{path}.target",
                    )
                )

        for idx, route in enumerate(assembly_ir.graph.event_routes):
            path = f"file.assemblies[{assembly_key}].graph.event_routes[{idx}]"
            if not isinstance(route, EventRouteIR):
                continue

            if not isinstance(route.source, str) or not route.source.strip():
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.event_routes.invalid_structure",
                        message="Event route source must be a non-empty string",
                        path=f"{path}.source",
                    )
                )
            elif route.source != "any" and route.source not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.event_routes.unknown_node",
                        message=f"Unknown node in event route source: {route.source}",
                        path=f"{path}.source",
                    )
                )

            if not isinstance(route.event, str) or not route.event.strip():
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.event_routes.invalid_structure",
                        message="Event route event name must be non-empty",
                        path=f"{path}.event",
                    )
                )

            if route.target not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.event_routes.unknown_node",
                        message=f"Unknown node in event route target: {route.target}",
                        path=f"{path}.target",
                    )
                )

        for idx, route in enumerate(assembly_ir.graph.error_routes):
            path = f"file.assemblies[{assembly_key}].graph.error_routes[{idx}]"
            if not isinstance(route, ErrorRouteIR):
                continue

            if route.source != "any" and route.source not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.error_routes.unknown_node",
                        message=f"Unknown node in error route source: {route.source}",
                        path=f"{path}.source",
                    )
                )

            if route.target not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.error_routes.unknown_node",
                        message=f"Unknown node in error route target: {route.target}",
                        path=f"{path}.target",
                    )
                )

        for idx, directive in enumerate(assembly_ir.graph.directives):
            path = f"file.assemblies[{assembly_key}].graph.directives[{idx}]"
            if not isinstance(directive, GraphDirectiveIR):
                continue

            if not self._is_valid_identifier(directive.name):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.directives.invalid_structure",
                        message=f"Directive name is not a valid identifier: {directive.name}",
                        path=f"{path}.name",
                    )
                )

            if not isinstance(directive.params, dict):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.directives.invalid_structure",
                        message="Directive params must be dict[str, ValueIR]",
                        path=f"{path}.params",
                    )
                )
            else:
                for param_key, param_value in directive.params.items():
                    if not isinstance(param_key, str) or not self._is_valid_value_ir(
                        param_value
                    ):
                        issues.append(
                            IRValidationIssue(
                                code="assembly.graph.directives.invalid_structure",
                                message=(
                                    "Directive params must contain ValueIR entries "
                                    "with string keys"
                                ),
                                path=(
                                    f"{path}.params[{param_key}]"
                                    if isinstance(param_key, str)
                                    else f"{path}.params"
                                ),
                            )
                        )

    def _validate_assembly_overrides_in_file(
        self,
        issues: list[IRValidationIssue],
        assembly_key: str,
        assembly_ir: AssemblyIR,
        known_personas: set[tuple[str, str]],
        known_clusters: set[tuple[str, str]],
    ):
        persona_names = {name for name, _ in known_personas}
        cluster_names = {name for name, _ in known_clusters}

        for idx, override in enumerate(assembly_ir.overrides):
            path = f"file.assemblies[{assembly_key}].overrides[{idx}]"
            if not isinstance(override, OverrideIR):
                continue

            kind = override.target_kind
            name = override.target_name
            version = override.target_version

            if kind == "persona":
                if name not in persona_names:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.unknown_target",
                            message=f"Unknown persona override target: {name}",
                            path=f"{path}.target_name",
                        )
                    )
                    continue

                if version is not None and (name, version) not in known_personas:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.unknown_version",
                            message=f"Unknown persona override version for {name}: {version}",
                            path=f"{path}.target_version",
                        )
                    )
                continue

            if kind == "cluster":
                if name not in cluster_names:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.unknown_target",
                            message=f"Unknown cluster override target: {name}",
                            path=f"{path}.target_name",
                        )
                    )
                    continue

                if version is not None and (name, version) not in known_clusters:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.unknown_version",
                            message=f"Unknown cluster override version for {name}: {version}",
                            path=f"{path}.target_version",
                        )
                    )
                continue

            if kind is None:
                if not isinstance(version, str) or not version.strip():
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.unknown_version",
                            message=(
                                "Override target version is required when target kind is omitted"
                            ),
                            path=f"{path}.target_version",
                        )
                    )
                    continue

                in_persona = (name, version) in known_personas
                in_cluster = (name, version) in known_clusters

                if in_persona and in_cluster:
                    issues.append(
                        IRValidationIssue(
                            code="assembly.overrides.ambiguous_target",
                            message=(
                                "Override target is ambiguous between persona and cluster: "
                                f"{name}@{version}"
                            ),
                            path=f"{path}.target_name",
                        )
                    )
                    continue

                if not in_persona and not in_cluster:
                    if name in persona_names or name in cluster_names:
                        issues.append(
                            IRValidationIssue(
                                code="assembly.overrides.unknown_version",
                                message=f"Unknown override version for {name}: {version}",
                                path=f"{path}.target_version",
                            )
                        )
                    else:
                        issues.append(
                            IRValidationIssue(
                                code="assembly.overrides.unknown_target",
                                message=f"Unknown override target: {name}",
                                path=f"{path}.target_name",
                            )
                        )
                continue

            issues.append(
                IRValidationIssue(
                    code="assembly.overrides.unknown_target",
                    message=f"Unknown override target kind: {kind}",
                    path=f"{path}.target_kind",
                )
            )

    def _validate_assembly_inputs_outputs_in_file(
        self,
        issues: list[IRValidationIssue],
        assembly_key: str,
        assembly_ir: AssemblyIR,
    ):
        if not isinstance(assembly_ir.outputs, dict):
            return

        known_node_ids = {
            node.id
            for node in assembly_ir.nodes.values()
            if isinstance(node, NodeIR) and isinstance(node.id, str)
        }

        for output_name, output_value in assembly_ir.outputs.items():
            path = f"file.assemblies[{assembly_key}].outputs[{output_name}]"

            if not isinstance(output_name, str):
                issues.append(
                    IRValidationIssue(
                        code="assembly.outputs.invalid_reference_structure",
                        message="Assembly output keys must be strings",
                        path=f"file.assemblies[{assembly_key}].outputs",
                    )
                )
                continue

            if not isinstance(output_value, ReferenceIR):
                issues.append(
                    IRValidationIssue(
                        code="assembly.outputs.invalid_reference_structure",
                        message="Assembly outputs must be ReferenceIR values",
                        path=path,
                    )
                )
                continue

            if (
                not isinstance(output_value.path, list)
                or len(output_value.path) < 2
                or any(not isinstance(p, str) for p in output_value.path)
            ):
                issues.append(
                    IRValidationIssue(
                        code="assembly.outputs.invalid_reference_structure",
                        message=(
                            "Assembly output reference must be list[str] with at least "
                            "node and field"
                        ),
                        path=f"{path}.path",
                    )
                )
                continue

            source_node = output_value.path[0]
            if source_node not in known_node_ids:
                issues.append(
                    IRValidationIssue(
                        code="assembly.outputs.unknown_source_node",
                        message=f"Unknown output source node: {source_node}",
                        path=f"{path}.path[0]",
                    )
                )

    def _validate_chorus_in_file(
        self,
        issues: list[IRValidationIssue],
        chorus_key: str,
        chorus_ir: ChorusIR,
        known_assembly_keys: set[str],
    ):
        """Cross-reference validation for a chorus against the rest of the file."""
        assembly_aliases = set(chorus_ir.assemblies.keys())
        base = f"file.choruses[{chorus_key}]"

        for alias, ref in chorus_ir.assemblies.items():
            if not isinstance(ref, AssemblyRefIR):
                continue
            assembly_key = f"{ref.name}@{ref.version}"
            if assembly_key not in known_assembly_keys:
                issues.append(
                    IRValidationIssue(
                        code="chorus.assemblies.unknown_target",
                        message=(
                            f"Chorus assembly alias '{alias}' references unknown assembly "
                            f"{ref.name}@{ref.version}"
                        ),
                        path=f"{base}.assemblies[{alias}]",
                    )
                )

        if chorus_ir.routing is not None:
            for field_name, field_value in chorus_ir.routing.values.items():
                for ref_path, alias in self._collect_chorus_routing_references(
                    field_value,
                    f"{base}.routing[{field_name}]",
                ):
                    if alias and alias not in assembly_aliases:
                        issues.append(
                            IRValidationIssue(
                                code="chorus.routing.unknown_assembly_alias",
                                message=(
                                    f"Routing field '{field_name}' references unknown assembly "
                                    f"alias: {alias}"
                                ),
                                path=ref_path,
                            )
                        )

            routing_edges = self._collect_chorus_routing_edges(chorus_ir.routing, assembly_aliases)
            for cycle in self._detect_chorus_routing_cycles(routing_edges):
                issues.append(
                    IRValidationIssue(
                        code="chorus.routing.cycle_detected",
                        message=f"Routing cycle detected: {' -> '.join(cycle)}",
                        path=f"{base}.routing",
                    )
                )

    def _collect_chorus_routing_references(
        self,
        value: ValueIR,
        path: str,
    ) -> list[tuple[str, str]]:
        references: list[tuple[str, str]] = []
        if isinstance(value, StringIR):
            references.append((path, value.value))
            return references
        if isinstance(value, ListIR):
            for idx, item in enumerate(value.items):
                references.extend(
                    self._collect_chorus_routing_references(item, f"{path}.items[{idx}]")
                )
            return references
        if isinstance(value, MapIR):
            for key, item in value.entries.items():
                references.extend(
                    self._collect_chorus_routing_references(item, f"{path}.entries[{key}]")
                )
            return references
        return references

    def _extract_chorus_routing_targets(self, value: ValueIR) -> set[str]:
        targets: set[str] = set()
        if isinstance(value, StringIR):
            if value.value:
                targets.add(value.value)
            return targets
        if isinstance(value, ListIR):
            for item in value.items:
                targets.update(self._extract_chorus_routing_targets(item))
            return targets
        if isinstance(value, MapIR):
            for key, item in value.entries.items():
                if key in {"to", "target", "next", "fallback", "default", "route"}:
                    targets.update(self._extract_chorus_routing_targets(item))
            return targets
        return targets

    def _collect_chorus_routing_edges(
        self,
        routing: RoutingIR,
        assembly_aliases: set[str],
    ) -> dict[str, set[str]]:
        edges: dict[str, set[str]] = {alias: set() for alias in assembly_aliases}
        for source_alias, value in routing.values.items():
            if source_alias not in assembly_aliases:
                continue
            edges[source_alias].update(
                target for target in self._extract_chorus_routing_targets(value) if target in assembly_aliases
            )
        return edges

    def _detect_chorus_routing_cycles(
        self,
        edges: dict[str, set[str]],
    ) -> list[list[str]]:
        cycles: list[list[str]] = []
        visiting: set[str] = set()
        visited: set[str] = set()
        stack: list[str] = []

        def dfs(node: str):
            if node in visited:
                return
            if node in visiting:
                if node in stack:
                    start = stack.index(node)
                    cycles.append(stack[start:] + [node])
                return
            visiting.add(node)
            stack.append(node)
            for target in sorted(edges.get(node, set())):
                dfs(target)
            stack.pop()
            visiting.remove(node)
            visited.add(node)

        for node in sorted(edges):
            dfs(node)
        return cycles

    def validate_chorus(self, chorus_ir: ChorusIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(chorus_ir, ChorusIR):
            issues.append(
                IRValidationIssue(
                    code="chorus.invalid_type",
                    message="Expected ChorusIR",
                    path="chorus",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(chorus_ir.name, str) or not chorus_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="chorus.name.invalid",
                    message="chorus name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(chorus_ir.version, str) or not chorus_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="chorus.version.invalid",
                    message="chorus version must be a non-empty string",
                    path="version",
                )
            )

        if not isinstance(chorus_ir.assemblies, dict):
            issues.append(
                IRValidationIssue(
                    code="chorus.assemblies.invalid_type",
                    message="assemblies must be a dict",
                    path="assemblies",
                )
            )
        else:
            if not chorus_ir.assemblies:
                issues.append(
                    IRValidationIssue(
                        code="chorus.assemblies.empty",
                        message="chorus must declare at least one assembly",
                        path="assemblies",
                    )
                )
            else:
                seen_alias_values: set[str] = set()
                seen_targets: dict[tuple[str, str], str] = {}
                for alias, ref in chorus_ir.assemblies.items():
                    if not isinstance(alias, str) or not alias.strip():
                        issues.append(
                            IRValidationIssue(
                                code="chorus.assemblies.invalid_name",
                                message="Assembly aliases must be non-empty strings",
                                path=f"assemblies[{alias}]",
                            )
                        )
                        continue
                    if not isinstance(ref, AssemblyRefIR):
                        issues.append(
                            IRValidationIssue(
                                code="chorus.assemblies.invalid_entry",
                                message=f"Assembly entry must be AssemblyRefIR, got {type(ref).__name__}",
                                path=f"assemblies[{alias}]",
                            )
                        )
                        continue
                    if ref.alias in seen_alias_values:
                        issues.append(
                            IRValidationIssue(
                                code="chorus.assemblies.duplicate_name",
                                message=f"Duplicate chorus assembly alias: {ref.alias}",
                                path=f"assemblies[{alias}]",
                            )
                        )
                    else:
                        seen_alias_values.add(ref.alias)
                    if not isinstance(ref.name, str) or not ref.name.strip() or not isinstance(ref.version, str) or not ref.version.strip():
                        issues.append(
                            IRValidationIssue(
                                code="chorus.assemblies.invalid_entry",
                                message="Assembly references must contain non-empty name and version",
                                path=f"assemblies[{alias}]",
                            )
                        )
                        continue
                    target = (ref.name, ref.version)
                    if target in seen_targets:
                        issues.append(
                            IRValidationIssue(
                                code="chorus.assemblies.duplicate_target",
                                message=(
                                    f"Duplicate assembly target {ref.name}@{ref.version} "
                                    f"(aliases: {seen_targets[target]}, {alias})"
                                ),
                                path=f"assemblies[{alias}]",
                            )
                        )
                    else:
                        seen_targets[target] = alias

        block_types = [
            ("routing", chorus_ir.routing, RoutingIR),
            ("providers", chorus_ir.providers, ProviderConfigIR),
            ("memory", chorus_ir.memory, MemoryConfigIR),
            ("safety", chorus_ir.safety, SafetyConfigIR),
            ("execution", chorus_ir.execution, ExecutionFlagsIR),
            ("metadata", chorus_ir.metadata, MetadataIR),
        ]
        for block_name, block_value, block_type in block_types:
            if block_value is None:
                continue
            if not isinstance(block_value, block_type):
                issues.append(
                    IRValidationIssue(
                        code=f"chorus.{block_name}.invalid_type",
                        message=f"{block_name} must be {block_type.__name__}",
                        path=block_name,
                    )
                )
                continue
            if not isinstance(block_value.values, dict):
                issues.append(
                    IRValidationIssue(
                        code=f"chorus.{block_name}.invalid_type",
                        message=f"{block_name}.values must be a dict[str, ValueIR]",
                        path=f"{block_name}.values",
                    )
                )
                continue
            self._validate_value_mapping(issues, block_name, block_value.values)

        if not isinstance(chorus_ir.uses, list):
            issues.append(
                IRValidationIssue(
                    code="chorus.uses.invalid_type",
                    message="uses must be a list",
                    path="uses",
                )
            )
        else:
            seen_use_aliases: set[str] = set()
            for idx, dep in enumerate(chorus_ir.uses):
                path = f"uses[{idx}]"
                if not isinstance(dep, DependencyIR):
                    issues.append(
                        IRValidationIssue(
                            code="chorus.uses.invalid_type",
                            message="uses must contain DependencyIR entries",
                            path=path,
                        )
                    )
                    continue
                if dep.alias in seen_use_aliases:
                    issues.append(
                        IRValidationIssue(
                            code="chorus.uses.duplicate_name",
                            message=f"Duplicate chorus dependency alias: {dep.alias}",
                            path=f"{path}.alias",
                        )
                    )
                else:
                    seen_use_aliases.add(dep.alias)

        if isinstance(chorus_ir.routing, RoutingIR):
            routing_edges = self._collect_chorus_routing_edges(
                chorus_ir.routing,
                set(chorus_ir.assemblies.keys()),
            )
            for cycle in self._detect_chorus_routing_cycles(routing_edges):
                issues.append(
                    IRValidationIssue(
                        code="chorus.routing.cycle_detected",
                        message=f"Routing cycle detected: {' -> '.join(cycle)}",
                        path="routing",
                    )
                )
            for field_name, field_value in chorus_ir.routing.values.items():
                for ref_path, alias in self._collect_chorus_routing_references(
                    field_value,
                    f"routing[{field_name}]",
                ):
                    if alias and alias not in chorus_ir.assemblies:
                        issues.append(
                            IRValidationIssue(
                                code="chorus.routing.unknown_assembly_alias",
                                message=(
                                    f"Routing field '{field_name}' references unknown assembly alias: "
                                    f"{alias}"
                                ),
                                path=ref_path,
                            )
                        )

        if issues:
            error_cls = self._error_type_for_issues(issues)
            raise error_cls(issues)

    def validate_file(self, file_ir: ChordFileIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(file_ir, ChordFileIR):
            issues.append(
                IRValidationIssue(
                    code="file.invalid_type",
                    message="Expected ChordFileIR",
                    path="file",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(file_ir.personas, dict):
            issues.append(
                IRValidationIssue(
                    code="file.personas.invalid_type",
                    message="personas must be a dict",
                    path="file.personas",
                )
            )

        if not isinstance(file_ir.clusters, dict):
            issues.append(
                IRValidationIssue(
                    code="file.clusters.invalid_type",
                    message="clusters must be a dict",
                    path="file.clusters",
                )
            )

        if not isinstance(file_ir.assemblies, dict):
            issues.append(
                IRValidationIssue(
                    code="file.assemblies.invalid_type",
                    message="assemblies must be a dict",
                    path="file.assemblies",
                )
            )

        if not isinstance(file_ir.profiles, dict):
            issues.append(
                IRValidationIssue(
                    code="file.profiles.invalid_type",
                    message="profiles must be a dict",
                    path="file.profiles",
                )
            )

        if not isinstance(file_ir.postures, dict):
            issues.append(
                IRValidationIssue(
                    code="file.postures.invalid_type",
                    message="postures must be a dict",
                    path="file.postures",
                )
            )

        if not isinstance(file_ir.expansions, dict):
            issues.append(
                IRValidationIssue(
                    code="file.expansions.invalid_type",
                    message="expansions must be a dict",
                    path="file.expansions",
                )
            )

        if not isinstance(file_ir.choruses, dict):
            issues.append(
                IRValidationIssue(
                    code="file.choruses.invalid_type",
                    message="choruses must be a dict",
                    path="file.choruses",
                )
            )

        if not isinstance(file_ir.scenas, dict):
            issues.append(
                IRValidationIssue(
                    code="file.scenas.invalid_type",
                    message="scenas must be a dict",
                    path="file.scenas",
                )
            )

        if issues:
            self._raise_validation_error(issues)

        for key, persona_ir in file_ir.personas.items():
            try:
                self.validate_persona(persona_ir)
            except IRValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.personas[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        for key, cluster_ir in file_ir.clusters.items():
            try:
                self.validate_cluster(cluster_ir)
            except IRValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.clusters[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        for key, assembly_ir in file_ir.assemblies.items():
            try:
                self.validate_assembly(assembly_ir)
            except IRValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.assemblies[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        for key, expansion_ir in file_ir.expansions.items():
            try:
                self.validate_expansion(expansion_ir)
            except IRValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.expansions[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        for key, chorus_ir in file_ir.choruses.items():
            try:
                self.validate_chorus(chorus_ir)
            except ChorusValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.choruses[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        for key, scena_ir in file_ir.scenas.items():
            try:
                self.validate_scena(scena_ir)
            except ScenaIRValidationError as exc:
                for issue in exc.issues:
                    issues.append(
                        IRValidationIssue(
                            code=issue.code,
                            message=issue.message,
                            path=f"file.scenas[{key}].{issue.path}",
                            severity=issue.severity,
                        )
                    )

        known_personas = {
            (p.name, p.version)
            for p in file_ir.personas.values()
            if isinstance(p, PersonaIR)
        }
        known_clusters = {
            (c.name, c.version)
            for c in file_ir.clusters.values()
            if isinstance(c, ClusterIR)
        }

        for key, assembly_ir in file_ir.assemblies.items():
            if isinstance(assembly_ir, AssemblyIR):
                self._validate_assembly_uses_in_file(
                    issues,
                    key,
                    assembly_ir,
                    known_personas,
                    known_clusters,
                )
                self._validate_assembly_nodes_in_file(
                    issues,
                    key,
                    assembly_ir,
                    known_personas,
                    known_clusters,
                )
                self._validate_assembly_graph_in_file(
                    issues,
                    key,
                    assembly_ir,
                )
                self._validate_assembly_overrides_in_file(
                    issues,
                    key,
                    assembly_ir,
                    known_personas,
                    known_clusters,
                )
                self._validate_assembly_inputs_outputs_in_file(
                    issues,
                    key,
                    assembly_ir,
                )

        # File-level uniqueness checks (name+version) per category.
        self._check_name_version_uniqueness(issues, "personas", file_ir.personas)
        self._check_name_version_uniqueness(issues, "clusters", file_ir.clusters)
        self._check_name_version_uniqueness(issues, "assemblies", file_ir.assemblies)
        self._check_name_version_uniqueness(issues, "profiles", file_ir.profiles)
        self._check_name_version_uniqueness(issues, "postures", file_ir.postures)
        self._check_name_version_uniqueness(issues, "expansions", file_ir.expansions)
        self._check_name_version_uniqueness(issues, "choruses", file_ir.choruses)
        self._check_name_version_uniqueness(issues, "scenas", file_ir.scenas)

        known_assembly_keys = set(file_ir.assemblies.keys())
        for key, chorus_ir in file_ir.choruses.items():
            if isinstance(chorus_ir, ChorusIR):
                self._validate_chorus_in_file(issues, key, chorus_ir, known_assembly_keys)

        known_chorus_keys = set(file_ir.choruses.keys())
        for key, scena_ir in file_ir.scenas.items():
            if isinstance(scena_ir, ScenaIR):
                self._validate_scena_in_file(issues, key, scena_ir, known_chorus_keys)

        # Recursive ValueIR correctness checks across all ValueIR-bearing fields.
        self._validate_file_value_ir(issues, file_ir)

        if issues:
            self._raise_validation_error(issues)

        # Dedicated minor profile validation runs only after core IR validation passes.
        validate_minor(file_ir)

    def validate_persona(self, persona_ir: PersonaIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(persona_ir, PersonaIR):
            issues.append(
                IRValidationIssue(
                    code="persona.invalid_type",
                    message="Expected PersonaIR",
                    path="persona",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(persona_ir.name, str) or not persona_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="persona.name.invalid",
                    message="persona name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(persona_ir.version, str) or not persona_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="persona.version.invalid",
                    message="persona version must be a non-empty string",
                    path="version",
                )
            )

            self._validate_profile_literal(issues, "profile", persona_ir.profile)

        if not isinstance(persona_ir.cognition, dict):
            issues.append(
                IRValidationIssue(
                    code="persona.cognition.invalid_type",
                    message="cognition must be a dict",
                    path="cognition",
                )
            )

        if not isinstance(persona_ir.config, dict):
            issues.append(
                IRValidationIssue(
                    code="persona.config.invalid_type",
                    message="config must be a dict",
                    path="config",
                )
            )

        if issues:
            self._raise_validation_error(issues)

    def validate_cluster(self, cluster_ir: ClusterIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(cluster_ir, ClusterIR):
            issues.append(
                IRValidationIssue(
                    code="cluster.invalid_type",
                    message="Expected ClusterIR",
                    path="cluster",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(cluster_ir.name, str) or not cluster_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="cluster.name.invalid",
                    message="cluster name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(cluster_ir.version, str) or not cluster_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="cluster.version.invalid",
                    message="cluster version must be a non-empty string",
                    path="version",
                )
            )

            self._validate_profile_literal(issues, "profile", cluster_ir.profile)

        if not isinstance(cluster_ir.cognition, dict):
            issues.append(
                IRValidationIssue(
                    code="cluster.cognition.invalid_type",
                    message="cognition must be a dict",
                    path="cognition",
                )
            )

        if not isinstance(cluster_ir.config, dict):
            issues.append(
                IRValidationIssue(
                    code="cluster.config.invalid_type",
                    message="config must be a dict",
                    path="config",
                )
            )

        if issues:
            self._raise_validation_error(issues)

    def validate_assembly(self, assembly_ir: AssemblyIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(assembly_ir, AssemblyIR):
            issues.append(
                IRValidationIssue(
                    code="assembly.invalid_type",
                    message="Expected AssemblyIR",
                    path="assembly",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(assembly_ir.name, str) or not assembly_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="assembly.name.invalid",
                    message="assembly name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(assembly_ir.version, str) or not assembly_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="assembly.version.invalid",
                    message="assembly version must be a non-empty string",
                    path="version",
                )
            )

            self._validate_profile_literal(issues, "profile", assembly_ir.profile)

        if not isinstance(assembly_ir.graph, GraphIR):
            issues.append(
                IRValidationIssue(
                    code="assembly.graph.invalid_type",
                    message="graph must be GraphIR",
                    path="graph",
                )
            )

        if not isinstance(assembly_ir.uses, list) or any(not isinstance(u, UseIR) for u in assembly_ir.uses):
            issues.append(
                IRValidationIssue(
                    code="assembly.uses.invalid_type",
                    message="uses must be list[UseIR]",
                    path="uses",
                )
            )

        if not isinstance(assembly_ir.overrides, list) or any(
            not isinstance(o, OverrideIR) for o in assembly_ir.overrides
        ):
            issues.append(
                IRValidationIssue(
                    code="assembly.overrides.invalid_type",
                    message="overrides must be list[OverrideIR]",
                    path="overrides",
                )
            )

        if not isinstance(assembly_ir.nodes, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.nodes.invalid_type",
                    message="nodes must be a dict",
                    path="nodes",
                )
            )
        elif any(not isinstance(v, NodeIR) for v in assembly_ir.nodes.values()):
            issues.append(
                IRValidationIssue(
                    code="assembly.nodes.invalid_type",
                    message="nodes must be dict[str, NodeIR]",
                    path="nodes",
                )
            )

        if not isinstance(assembly_ir.inputs, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.inputs.invalid_type",
                    message="inputs must be a dict",
                    path="inputs",
                )
            )

        if not isinstance(assembly_ir.outputs, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.outputs.invalid_type",
                    message="outputs must be a dict",
                    path="outputs",
                )
            )

        if not isinstance(assembly_ir.memory, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.memory.invalid_type",
                    message="memory must be a dict",
                    path="memory",
                )
            )

        if not isinstance(assembly_ir.metadata, dict):
            issues.append(
                IRValidationIssue(
                    code="assembly.metadata.invalid_type",
                    message="metadata must be a dict",
                    path="metadata",
                )
            )

        if not isinstance(assembly_ir.hooks, dict) or any(
            not isinstance(v, HookIR) for v in assembly_ir.hooks.values()
        ):
            issues.append(
                IRValidationIssue(
                    code="assembly.hooks.invalid_type",
                    message="hooks must be dict[str, HookIR]",
                    path="hooks",
                )
            )

        if not isinstance(assembly_ir.signals, dict) or any(
            not isinstance(v, SignalIR) for v in assembly_ir.signals.values()
        ):
            issues.append(
                IRValidationIssue(
                    code="assembly.signals.invalid_type",
                    message="signals must be dict[str, SignalIR]",
                    path="signals",
                )
            )

        if isinstance(assembly_ir.graph, GraphIR):
            if not isinstance(assembly_ir.graph.edges, list) or any(
                not isinstance(e, EdgeIR) for e in assembly_ir.graph.edges
            ):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.edges.invalid_type",
                        message="graph.edges must be list[EdgeIR]",
                        path="graph.edges",
                    )
                )

            if not isinstance(assembly_ir.graph.directives, list) or any(
                not isinstance(d, GraphDirectiveIR) for d in assembly_ir.graph.directives
            ):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.directives.invalid_type",
                        message="graph.directives must be list[GraphDirectiveIR]",
                        path="graph.directives",
                    )
                )

            if not isinstance(assembly_ir.graph.event_routes, list) or any(
                not isinstance(r, EventRouteIR) for r in assembly_ir.graph.event_routes
            ):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.event_routes.invalid_type",
                        message="graph.event_routes must be list[EventRouteIR]",
                        path="graph.event_routes",
                    )
                )

            if not isinstance(assembly_ir.graph.error_routes, list) or any(
                not isinstance(r, ErrorRouteIR) for r in assembly_ir.graph.error_routes
            ):
                issues.append(
                    IRValidationIssue(
                        code="assembly.graph.error_routes.invalid_type",
                        message="graph.error_routes must be list[ErrorRouteIR]",
                        path="graph.error_routes",
                    )
                )

        if issues:
            self._raise_validation_error(issues)

    def validate_expansion(self, expansion_ir: ExpansionIR):
        issues: list[IRValidationIssue] = []

        if not isinstance(expansion_ir, ExpansionIR):
            issues.append(
                IRValidationIssue(
                    code="expansion.invalid_type",
                    message="Expected ExpansionIR",
                    path="expansion",
                )
            )
            self._raise_validation_error(issues)

        if not isinstance(expansion_ir.name, str) or not expansion_ir.name.strip():
            issues.append(
                IRValidationIssue(
                    code="expansion.name.invalid",
                    message="expansion name must be a non-empty string",
                    path="name",
                )
            )

        if not isinstance(expansion_ir.version, str) or not expansion_ir.version.strip():
            issues.append(
                IRValidationIssue(
                    code="expansion.version.invalid",
                    message="expansion version must be a non-empty string",
                    path="version",
                )
            )

        if expansion_ir.category not in self._EXPANSION_CATEGORIES:
            issues.append(
                IRValidationIssue(
                    code="expansion.category.invalid",
                    message=f"unknown expansion category: {expansion_ir.category}",
                    path="category",
                )
            )

        if not isinstance(expansion_ir.fields, dict):
            issues.append(
                IRValidationIssue(
                    code="expansion.fields.invalid_type",
                    message="expansion fields must be dict[str, ValueIR]",
                    path="fields",
                )
            )

        if not isinstance(expansion_ir.uses, list):
            issues.append(
                IRValidationIssue(
                    code="expansion.uses.invalid_type",
                    message="expansion uses must be list[ExpansionDependencyIR]",
                    path="uses",
                )
            )
        else:
            for idx, dep in enumerate(expansion_ir.uses):
                dep_path = f"uses[{idx}]"
                if not isinstance(dep, ExpansionDependencyIR):
                    issues.append(
                        IRValidationIssue(
                            code="expansion.uses.invalid_type",
                            message="expansion uses entries must be ExpansionDependencyIR",
                            path=dep_path,
                        )
                    )
                    continue
                if dep.category not in self._EXPANSION_CATEGORIES:
                    issues.append(
                        IRValidationIssue(
                            code="expansion.uses.invalid_category",
                            message=f"unknown expansion dependency category: {dep.category}",
                            path=f"{dep_path}.category",
                        )
                    )

        self._validate_profile_literal(issues, "profile", expansion_ir.profile)

        if issues:
            self._raise_validation_error(issues)


__all__ = [
    "DuplicateIdentifierError",
    "ExpansionCategoryValidationError",
    "InvalidGraphError",
    "InvalidOverrideError",
    "InvalidStructureError",
    "InvalidValueError",
    "IRValidationError",
    "IRValidationIssue",
    "IRValidator",
    "UnknownReferenceError",
]
