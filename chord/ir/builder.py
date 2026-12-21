"""
IRBuilder: AST → IR conversion orchestrator.

Converts ANTLR AST (dict-based from chord/parser/ast.py) into canonical IR dataclasses
defined in chord/ir/types.py, following the IR Builder Normalisation Contract.

Contract location: .fugue/history/2026-03-27-ir-builder-normalisation-contract.md
"""

from __future__ import annotations

import math
import re
import ast
import copy
import warnings
from dataclasses import dataclass, field
from typing import Any, Literal, cast

from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    AssemblyIR,
    AssemblyRefIR,
    BindingDeclIR,
    BooleanIR,
    BranchIR,
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    ConditionalIR,
    ConcurrencyDeterminismIR,
    DependencyIR,
    DenyIR,
    DependencyEdgeIR,
    EdgeIR,
    ForEachIR,
    ExecutionFlagsIR,
    ExpansionDependencyIR,
    ExpansionIR,
    ErrorRouteIR,
    EventRouteIR,
    EXPRESSION_OPS,
    GraphDirectiveIR,
    GraphIR,
    HeredocIR,
    HookIR,
    InterpolatedStringIR,
    InterpolationIR,
    IngressIR,
    IngressEntryIR,
    FilterCallIR,
    ListIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NameVersionRef,
    NodeIR,
    NullIR,
    NumberIR,
    PersonaIR,
    PostureDefinitionIR,
    ProfileDefinitionIR,
    ProviderConfigIR,
    ReferenceIR,
    ResourceCategoryIR,
    RegistryOverlayIR,
    ResourcesIR,
    RunChorusIR,
    RoutingIR,
    SafetyConfigIR,
    ScenaIR,
    StageGovernanceIR,
    StageIR,
    TransitionIR,
    InvocationIR,
    ScalarIR,
    SignalIR,
    StringIR,
    OverrideIR,
    UseIR,
    ValueIR,
    tag_derived,
)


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


def _is_capitalcase_dsl_name(name: str) -> bool:
    """J.3 (4B.3): True if ``name`` is a CapitalCase DSL invocation name.

    A CapitalCase DSL name has no underscores and contains at least one
    uppercase letter (e.g. ``FileRead``). Legacy snake_case provider IDs
    (e.g. ``file_read``) are not DSL names and are left unmapped.
    """
    return "_" not in name and any(ch.isupper() for ch in name)


def _dsl_name_to_provider_id(name: str) -> str:
    """J.3 (4B.3): Map a CapitalCase DSL name to its provider canonical ID.

    Reverse of the derivation rule (split canonical ID on underscores,
    capitalise each segment, concatenate): ``FileRead -> file_read``,
    ``JsonValidate -> json_validate``, ``TextSplit -> text_split``.
    """
    out: list[str] = []
    for index, ch in enumerate(name):
        if ch.isupper() and index > 0:
            out.append("_")
        out.append(ch.lower())
    return "".join(out)


class IRBuilder:
    """
    Top-level orchestrator for AST → IR conversion.
    
    Public entrypoints:
    - build_file_ir(ast_file) -> ChordFileIR
    - build_persona_ir(ast_persona) -> PersonaIR
    - build_cluster_ir(ast_cluster) -> ClusterIR
    - build_assembly_ir(ast_assembly) -> AssemblyIR
    
    All operations follow the IR Builder Normalisation Contract.
    No validation or resolution occurs during building — these are deferred to Tasks 3-5.
    """

    def __init__(self, debug: bool = False):
        """
        Initialize the IRBuilder.
        
        Args:
            debug: Enable debug logging during conversion.
        """
        self.debug = debug
        self._persona_uses: dict[str, dict[str, list[str]]] = {}
        # Batch K (Addendum 7 §6): deterministic parser/IR-level diagnostics.
        # Each entry: {code, severity, category, message}.
        self.diagnostics: list[dict[str, str]] = []

    def log(self, message: str):
        if self.debug:
            print(message)

    # ========================================================================
    # Shared Utility Methods (Ticket 2.7)
    # ========================================================================

    def get_identifier(self, ctx: Any) -> str:
        """
        Extract an identifier-like string from common AST shapes.

        Supports:
        - str -> str
        - dict with keys: id/name/identifier/value
        - objects exposing getText() (ANTLR style)
        """
        if ctx is None:
            return ""
        if isinstance(ctx, str):
            return ctx
        if isinstance(ctx, dict):
            for key in ("id", "name", "identifier", "value"):
                val = ctx.get(key)
                if isinstance(val, str) and val:
                    return val
            return ""
        if hasattr(ctx, "getText"):
            try:
                return str(ctx.getText())
            except Exception:
                return ""
        return str(ctx)

    def get_name_version(self, ctx: Any) -> NameVersionRef:
        """
        Extract NameVersionRef from AST name/version shapes.

        Supports:
        - NameVersionRef instance
        - dict with name/version
        - string "name@version"
        """
        if isinstance(ctx, NameVersionRef):
            return ctx

        if isinstance(ctx, dict):
            name = self.get_identifier(ctx.get("name"))
            version = self.get_identifier(ctx.get("version"))
            if not name or not version:
                raise ValueError(f"Expected name/version in context: {ctx}")
            return NameVersionRef(name=name, version=version)

        if isinstance(ctx, str):
            if "@" not in ctx:
                raise ValueError(f"Expected name@version string, got: {ctx}")
            return NameVersionRef.from_string(ctx)

        raise ValueError(f"Unsupported name/version context: {type(ctx)}")

    def get_optional_block(self, ctx: Any) -> Any:
        """
        Return optional block payload from common wrapper shapes.

        If input is a wrapper dict, returns one of body/value/map/block,
        otherwise returns the input unchanged.
        """
        if ctx is None:
            return None
        if isinstance(ctx, dict):
            for key in ("body", "value", "map", "block"):
                if key in ctx:
                    return ctx[key]
        return ctx

    def map_fields(self, ast_map: Any) -> dict[str, ValueIR]:
        """
        Convert common AST field/map shapes to dict[str, ValueIR].

        Supports:
        - dict[str, Any]
        - list[dict[str, Any]]
        """
        if ast_map is None:
            return {}

        if isinstance(ast_map, dict):
            return {k: self.convert_value(v) for k, v in ast_map.items()}

        if isinstance(ast_map, list):
            out: dict[str, ValueIR] = {}
            use_profile_refs: list[str] = []
            has_non_string_ref = False
            for item in ast_map:
                if not isinstance(item, dict):
                    continue
                for key, value in item.items():
                    converted = self.convert_value(value)
                    if key == "use_profile":
                        if isinstance(converted, StringIR):
                            # Repeated `use profile` entries collapse deterministically
                            # (spec §5.5): preserve order of appearance, drop duplicates.
                            if converted.value not in use_profile_refs:
                                use_profile_refs.append(converted.value)
                            continue
                        has_non_string_ref = True
                    out[key] = converted
            if use_profile_refs and not has_non_string_ref:
                if len(use_profile_refs) == 1:
                    out["use_profile"] = StringIR(value=use_profile_refs[0])
                else:
                    out["use_profile"] = ListIR(
                        items=[StringIR(value=ref) for ref in use_profile_refs]
                    )
            return out

        return {}

    @staticmethod
    def _extract_profile(fields: dict[str, ValueIR]) -> str | None:
        raw = fields.pop("profile", None)
        if raw is None:
            return None
        if not isinstance(raw, StringIR):
            raise ValueError("profile must be a string literal")
        return raw.value

    @staticmethod
    def _extract_profile_refs(fields: dict[str, ValueIR]) -> list[str]:
        raw = fields.pop("use_profile", None)
        if raw is None:
            return []
        if isinstance(raw, StringIR):
            return [raw.value]
        if isinstance(raw, ListIR):
            refs: list[str] = []
            for item in raw.items:
                if not isinstance(item, StringIR):
                    raise ValueError("use_profile entries must be string literals")
                refs.append(item.value)
            return refs
        raise ValueError("use_profile must be a string literal")

    @staticmethod
    def _merge_profile_refs(*ref_lists: list[str]) -> list[str]:
        """Order-preserving dedup across collated split declarations (spec §5.5)."""
        merged: list[str] = []
        for refs in ref_lists:
            for ref in refs:
                if ref not in merged:
                    merged.append(ref)
        return merged

    @staticmethod
    def _extract_map_block(fields: dict[str, ValueIR], key: str) -> dict[str, ValueIR]:
        raw = fields.pop(key, None)
        if raw is None:
            return {}
        if not isinstance(raw, MapIR):
            raise ValueError(f"{key} must be a map")
        return dict(raw.entries)

    @staticmethod
    def _extract_string_list(fields: dict[str, ValueIR], key: str) -> list[str]:
        raw = fields.pop(key, None)
        if raw is None:
            return []
        if not isinstance(raw, ListIR):
            raise ValueError(f"{key} must be a list")
        values: list[str] = []
        for item in raw.items:
            if not isinstance(item, StringIR):
                raise ValueError(f"{key} entries must be string literals")
            values.append(item.value)
        return values

    def list_values(self, ast_list: Any) -> list[ValueIR]:
        """Convert list-like AST payload to list[ValueIR]."""
        if ast_list is None:
            return []
        if not isinstance(ast_list, list):
            return []
        return [self.convert_value(v) for v in ast_list]

    def convert_scalar_value(self, ast_value: Any) -> ScalarIR:
        """Convert AST scalar payloads into ScalarIR values."""
        value_ir = self.convert_value(ast_value)
        if not isinstance(value_ir, ScalarIR):
            raise ValueError(f"Expected scalar value, got {type(value_ir).__name__}")
        return value_ir

    def build_file_ir(self, ast_file: dict[str, Any]) -> ChordFileIR:
        """
        Convert an AST file into ChordFileIR.
        
        Args:
            ast_file: Dict-based AST from chord.parser.ast.ChordFileVisitor
        
        Returns:
            ChordFileIR containing all personas, clusters, and assemblies.
        
        Raises:
            ValueError: If unknown top-level declarations are present.
        """
        if not isinstance(ast_file, dict):
            raise ValueError(f"Expected file AST dict, got {type(ast_file)}")
        if ast_file.get("type") != "chord_file":
            raise ValueError(f"Expected chord_file AST, got {ast_file.get('type')}")

        # Per-file builder state (Addendum 7): uses directives are per-file,
        # and diagnostics must not leak across build_file_ir invocations.
        self._persona_uses = {}
        self.diagnostics = []

        declarations = ast_file.get("declarations") or []
        if not isinstance(declarations, list):
            raise ValueError("Expected chord_file.declarations to be a list")

        personas: dict[str, PersonaIR] = {}
        clusters: dict[str, ClusterIR] = {}
        assemblies: dict[str, AssemblyIR] = {}
        expansions: dict[str, ExpansionIR] = {}
        profiles: dict[str, ProfileDefinitionIR] = {}
        postures: dict[str, PostureDefinitionIR] = {}
        choruses: dict[str, ChorusIR] = {}
        scenas: dict[str, list[ScenaIR]] = {}

        for decl in declarations:
            if not isinstance(decl, dict):
                continue

            decl_type = decl.get("type")

            if decl_type in {"persona_cognition", "persona_config", "persona"}:
                persona_ir = self.build_persona_ir(decl)
                key = f"{persona_ir.name}@{persona_ir.version}"
                existing = personas.get(key)
                if existing is None:
                    personas[key] = persona_ir
                else:
                    # Collate split declarations into one PersonaIR while preserving distinction.
                    cognition = existing.cognition
                    config = existing.config
                    if persona_ir.cognition:
                        cognition = persona_ir.cognition
                    if persona_ir.config:
                        config = persona_ir.config
                    personas[key] = PersonaIR(
                        name=existing.name,
                        version=existing.version,
                        cognition=cognition,
                        config=config,
                        profile=persona_ir.profile if persona_ir.profile is not None else existing.profile,
                        profile_refs=self._merge_profile_refs(
                            existing.profile_refs, persona_ir.profile_refs
                        ),
                        identity={**existing.identity, **persona_ir.identity},
                        governance={**existing.governance, **persona_ir.governance},
                        compatibility={**existing.compatibility, **persona_ir.compatibility},
                        inheritance={**existing.inheritance, **persona_ir.inheritance},
                        visibility={**existing.visibility, **persona_ir.visibility},
                        imports={**existing.imports, **persona_ir.imports},
                        overrides={**existing.overrides, **persona_ir.overrides},
                        capabilities={**existing.capabilities, **persona_ir.capabilities},
                    )

            elif decl_type in {"cluster_cognition", "cluster_config"}:
                cluster_ir = self.build_cluster_ir(decl)
                key = f"{cluster_ir.name}@{cluster_ir.version}"
                existing = clusters.get(key)
                if existing is None:
                    clusters[key] = cluster_ir
                else:
                    # Collate split declarations into one ClusterIR while preserving distinction.
                    cognition = existing.cognition
                    config = existing.config
                    if cluster_ir.cognition:
                        cognition = cluster_ir.cognition
                    if cluster_ir.config:
                        config = cluster_ir.config
                    clusters[key] = ClusterIR(
                        name=existing.name,
                        version=existing.version,
                        cognition=cognition,
                        config=config,
                        profile=cluster_ir.profile if cluster_ir.profile is not None else existing.profile,
                        profile_refs=self._merge_profile_refs(
                            existing.profile_refs, cluster_ir.profile_refs
                        ),
                        identity={**existing.identity, **cluster_ir.identity},
                        governance={**existing.governance, **cluster_ir.governance},
                        compatibility={**existing.compatibility, **cluster_ir.compatibility},
                    )

            elif decl_type == "assembly":
                assembly_ir = self.build_assembly_ir(decl)
                key = f"{assembly_ir.name}@{assembly_ir.version}"
                assemblies[key] = assembly_ir

            elif decl_type == "expansion":
                expansion_ir = self.build_expansion_ir(decl)
                key = f"{expansion_ir.category}:{expansion_ir.name}@{expansion_ir.version}"
                expansions[key] = expansion_ir

            elif decl_type == "profile_decl":
                profile_ir = self.build_profile_definition_ir(decl)
                key = f"{profile_ir.name}@{profile_ir.version}"
                profiles[key] = profile_ir

            elif decl_type == "posture_decl":
                posture_ir = self.build_posture_definition_ir(decl)
                key = f"{posture_ir.name}@{posture_ir.version}"
                postures[key] = posture_ir

            elif decl_type == "chorus":
                chorus_ir = self.build_chorus_ir(decl)
                key = f"{chorus_ir.name}@{chorus_ir.version}"
                choruses[key] = chorus_ir

            elif decl_type == "scena":
                scena_ir = self.build_scena_ir(decl)
                key = f"{scena_ir.name}@{scena_ir.version}"
                if key not in scenas:
                    scenas[key] = []
                scenas[key].append(scena_ir)

            else:
                raise ValueError(f"Unknown top-level declaration type: {decl_type}")

        # Run Scena Merger
        from chord.lowering.scena_merge import ScenaMerger
        merger = ScenaMerger()
        merged_scenas = merger.merge_scenas(scenas)

        self._resolve_persona_uses(personas)

        self.log(
            "build_file_ir: "
            f"personas={len(personas)} clusters={len(clusters)} "
            f"assemblies={len(assemblies)} profiles={len(profiles)} "
            f"postures={len(postures)} expansions={len(expansions)} "
            f"choruses={len(choruses)} scenas={len(merged_scenas)}"
        )
        return ChordFileIR(
            personas=personas,
            clusters=clusters,
            assemblies=assemblies,
            profiles=profiles,
            postures=postures,
            expansions=expansions,
            choruses=choruses,
            scenas=merged_scenas,
        )

    def build_profile_definition_ir(self, ast_profile: dict[str, Any]) -> ProfileDefinitionIR:
        if not isinstance(ast_profile, dict):
            raise ValueError(f"Expected profile AST dict, got {type(ast_profile)}")
        if ast_profile.get("type") != "profile_decl":
            raise ValueError(f"Unsupported profile declaration type: {ast_profile.get('type')}")

        try:
            name_ref = self.get_name_version(ast_profile.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Profile declaration missing name/version: {ast_profile}") from exc

        body = ast_profile.get("body") or []
        if not isinstance(body, list):
            raise ValueError("Profile declaration body must be a list")

        fields = self.map_fields(body)
        posture = self._extract_profile(fields)
        identity = self._extract_map_block(fields, "identity")
        governance = self._extract_map_block(fields, "governance")
        compatibility = self._extract_map_block(fields, "compatibility")

        return ProfileDefinitionIR(
            name=name_ref.name,
            version=name_ref.version,
            posture=posture,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
            metadata=fields,
        )

    def build_posture_definition_ir(self, ast_posture: dict[str, Any]) -> PostureDefinitionIR:
        if not isinstance(ast_posture, dict):
            raise ValueError(f"Expected posture AST dict, got {type(ast_posture)}")
        if ast_posture.get("type") != "posture_decl":
            raise ValueError(f"Unsupported posture declaration type: {ast_posture.get('type')}")

        try:
            name_ref = self.get_name_version(ast_posture.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Posture declaration missing name/version: {ast_posture}") from exc

        body = ast_posture.get("body") or []
        if not isinstance(body, list):
            raise ValueError("Posture declaration body must be a list")

        fields = self.map_fields(body)
        requires = self._extract_map_block(fields, "requires")
        forbids = self._extract_map_block(fields, "forbids")
        defaults = self._extract_map_block(fields, "defaults")
        compatibility = self._extract_map_block(fields, "compatibility")

        return PostureDefinitionIR(
            name=name_ref.name,
            version=name_ref.version,
            requires=requires,
            forbids=forbids,
            defaults=defaults,
            compatibility=compatibility,
            metadata=fields,
        )

    def build_expansion_ir(self, ast_expansion: dict[str, Any]) -> ExpansionIR:
        if not isinstance(ast_expansion, dict):
            raise ValueError(f"Expected expansion AST dict, got {type(ast_expansion)}")

        if ast_expansion.get("type") != "expansion":
            raise ValueError(f"Unsupported expansion declaration type: {ast_expansion.get('type')}")

        try:
            name_ref = self.get_name_version(ast_expansion.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Expansion declaration missing name/version: {ast_expansion}") from exc

        category = ast_expansion.get("category")
        if not isinstance(category, str) or not category:
            raise ValueError("Expansion declaration missing category")
        if category not in _EXPANSION_CATEGORIES:
            raise ValueError(f"Unknown expansion category: {category}")

        body = ast_expansion.get("body") or []
        if not isinstance(body, list):
            raise ValueError("Expansion body must be a list")

        fields = self.map_fields(body)
        profile = self._extract_profile(fields)
        uses_raw = fields.pop("uses", None)

        uses: list[ExpansionDependencyIR] = []
        if uses_raw is not None:
            if not isinstance(uses_raw, ListIR):
                raise ValueError("Expansion uses must be a list")
            for item in uses_raw.items:
                if not isinstance(item, MapIR):
                    raise ValueError("Expansion uses entries must be maps")
                category_val = item.entries.get("category")
                name_val = item.entries.get("name")
                version_val = item.entries.get("version")
                alias_val = item.entries.get("as")
                if not isinstance(category_val, StringIR):
                    raise ValueError("Expansion uses entry missing category")
                if category_val.value not in _EXPANSION_CATEGORIES:
                    raise ValueError(f"Unknown expansion uses category: {category_val.value}")
                if not isinstance(name_val, StringIR):
                    raise ValueError("Expansion uses entry missing name")
                if not isinstance(version_val, StringIR):
                    raise ValueError("Expansion uses entry missing version")
                alias = alias_val.value if isinstance(alias_val, StringIR) else None
                uses.append(
                    ExpansionDependencyIR(
                        category=category_val.value,
                        name=name_val.value,
                        version=version_val.value,
                        alias=alias,
                    )
                )

        return ExpansionIR(
            name=name_ref.name,
            version=name_ref.version,
            category=category,
            fields=fields,
            uses=uses,
            profile=profile,
        )

    def build_chorus_ir(self, ast_chorus: dict[str, Any]) -> ChorusIR:
        """
        Convert an AST chorus declaration into ChorusIR.

        Args:
            ast_chorus: Dict-based AST for a chorus declaration (type == 'chorus').

        Returns:
            ChorusIR with assembly references and optional config blocks populated.
        """
        if not isinstance(ast_chorus, dict):
            raise ValueError(f"Expected chorus AST dict, got {type(ast_chorus)}")

        if ast_chorus.get("type") != "chorus":
            raise ValueError(f"Unsupported chorus declaration type: {ast_chorus.get('type')}")

        try:
            name_ref = self.get_name_version(ast_chorus.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Chorus declaration missing name/version: {ast_chorus}") from exc

        assemblies: dict[str, AssemblyRefIR] = {}
        routing: RoutingIR | None = None
        providers: ProviderConfigIR | None = None
        memory: MemoryConfigIR | None = None
        safety: SafetyConfigIR | None = None
        execution: ExecutionFlagsIR | None = None
        uses: list[DependencyIR] = []
        metadata: MetadataIR | None = None
        profile_refs: list[str] = []
        identity: dict[str, ValueIR] = {}
        governance: dict[str, ValueIR] = {}
        compatibility: dict[str, ValueIR] = {}

        body = ast_chorus.get("body") or []
        if not isinstance(body, list):
            body = [body]

        for section in body:
            if not isinstance(section, dict):
                continue
            for key, value in section.items():
                if key == "assemblies":
                    assemblies = self._build_chorus_assemblies(value)
                elif key == "routing":
                    routing = RoutingIR(values=self.map_fields(value))
                elif key == "providers":
                    providers = ProviderConfigIR(values=self.map_fields(value))
                elif key == "memory":
                    memory = MemoryConfigIR(values=self.map_fields(value))
                elif key == "safety":
                    safety = SafetyConfigIR(values=self.map_fields(value))
                elif key == "execution":
                    execution = ExecutionFlagsIR(values=self.map_fields(value))
                elif key == "uses":
                    uses = self._build_chorus_uses(value)
                elif key == "metadata":
                    metadata = MetadataIR(values=self.map_fields(value))
                elif key == "use_profile":
                    if isinstance(value, str):
                        profile_refs.append(value)
                elif key == "identity":
                    if isinstance(value, dict):
                        identity = self.map_fields(value)
                elif key == "governance":
                    if isinstance(value, dict):
                        governance = self.map_fields(value)
                elif key == "compatibility":
                    if isinstance(value, dict):
                        compatibility = self.map_fields(value)

        return ChorusIR(
            name=name_ref.name,
            version=name_ref.version,
            assemblies=assemblies,
            routing=routing,
            providers=providers,
            memory=memory,
            safety=safety,
            execution=execution,
            uses=uses,
            metadata=metadata,
            profile_refs=profile_refs,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
        )

    def build_scena_ir(self, ast_scena: dict[str, Any]) -> ScenaIR:
        """
        Convert an AST scena declaration into ScenaIR.

        Args:
            ast_scena: Dict-based AST for a scena declaration (type == 'scena').

        Returns:
            ScenaIR with all scena config blocks normalized to typed wrapper blocks.
        """
        if not isinstance(ast_scena, dict):
            raise ValueError(f"Expected scena AST dict, got {type(ast_scena)}")

        if ast_scena.get("type") != "scena":
            raise ValueError(f"Unsupported scena declaration type: {ast_scena.get('type')}")

        try:
            name_ref = self.get_name_version(ast_scena.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Scena declaration missing name/version: {ast_scena}") from exc

        resources = ResourcesIR(categories={})
        providers = ProviderConfigIR(values={})
        memory = MemoryConfigIR(values={})
        safety = SafetyConfigIR(values={})
        ingress = IngressIR(entries={})
        allow = AllowIR(patterns={})
        deny = DenyIR(patterns={})
        registry = RegistryOverlayIR(entries={})
        run = RunChorusIR(name="", version="")
        stages: dict[str, StageIR] = {}
        entry_stage: str | None = None
        implicit_entry: bool = False  # Track if entry_stage was inferred
        block_presence: dict[str, str] = {}  # Track: explicit/empty/implicit for each block
        uses: list[DependencyIR] = []
        metadata = MetadataIR(values={})
        profile_refs: list[str] = []
        identity: dict[str, ValueIR] = {}
        governance: dict[str, ValueIR] = {}
        compatibility: dict[str, ValueIR] = {}
        outputs: dict[str, ValueIR] = {}

        body = ast_scena.get("body") or []
        if not isinstance(body, list):
            body = [body]

        for section in body:
            if not isinstance(section, dict):
                continue
            for key, value in section.items():
                if key == "resources":
                    resource_categories: dict[str, ResourceCategoryIR] = {}
                    if isinstance(value, dict):
                        for category_name, category_entries in value.items():
                            if not isinstance(category_name, str):
                                continue
                            entries: dict[str, ScalarIR] = {}
                            if isinstance(category_entries, dict):
                                for entry_name, entry_value in category_entries.items():
                                    if not isinstance(entry_name, str):
                                        continue
                                    entries[entry_name] = self.convert_scalar_value(entry_value)
                            resource_categories[category_name] = ResourceCategoryIR(
                                name=category_name,
                                entries=entries,
                            )
                    resources = ResourcesIR(categories=resource_categories)
                elif key == "providers":
                    providers = ProviderConfigIR(values=self.map_fields(value))
                elif key == "memory":
                    memory = MemoryConfigIR(values=self.map_fields(value))
                elif key == "safety":
                    safety = SafetyConfigIR(values=self.map_fields(value))
                elif key == "ingress":
                    ingress_entries: dict[str, IngressEntryIR] = {}
                    if isinstance(value, dict):
                        for entry_name, entry_fields in value.items():
                            if not isinstance(entry_name, str):
                                continue
                            fields: dict[str, ScalarIR] = {}
                            if isinstance(entry_fields, dict):
                                for field_name, field_value in entry_fields.items():
                                    if not isinstance(field_name, str):
                                        continue
                                    fields[field_name] = self.convert_scalar_value(field_value)
                            ingress_entries[entry_name] = IngressEntryIR(
                                name=entry_name,
                                fields=fields,
                            )
                    ingress = IngressIR(entries=ingress_entries)
                elif key == "allow":
                    allow_patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]] = {}
                    if isinstance(value, dict):
                        for pattern_kind, pattern_value in value.items():
                            if not isinstance(pattern_kind, str):
                                continue
                            if isinstance(pattern_value, list):
                                allow_patterns[pattern_kind] = [
                                    ArtifactPatternIR(kind=pattern_kind, pattern=str(item))
                                    for item in pattern_value
                                ]
                            else:
                                allow_patterns[pattern_kind] = ArtifactPatternIR(
                                    kind=pattern_kind,
                                    pattern=str(pattern_value),
                                )
                    allow = AllowIR(patterns=allow_patterns)
                elif key == "deny":
                    deny_patterns: dict[str, ArtifactPatternIR | list[ArtifactPatternIR]] = {}
                    if isinstance(value, dict):
                        for pattern_kind, pattern_value in value.items():
                            if not isinstance(pattern_kind, str):
                                continue
                            if isinstance(pattern_value, list):
                                deny_patterns[pattern_kind] = [
                                    ArtifactPatternIR(kind=pattern_kind, pattern=str(item))
                                    for item in pattern_value
                                ]
                            else:
                                deny_patterns[pattern_kind] = ArtifactPatternIR(
                                    kind=pattern_kind,
                                    pattern=str(pattern_value),
                                )
                    deny = DenyIR(patterns=deny_patterns)
                elif key == "registry":
                    registry_entries: dict[str, ScalarIR] = {}
                    if isinstance(value, dict):
                        for entry_name, entry_value in value.items():
                            if not isinstance(entry_name, str):
                                continue
                            registry_entries[entry_name] = self.convert_scalar_value(entry_value)
                    registry = RegistryOverlayIR(entries=registry_entries)
                elif key == "run":
                    chorus_ref = value.get("chorus") if isinstance(value, dict) else None
                    if isinstance(chorus_ref, str) and "@" in chorus_ref:
                        run_ref = NameVersionRef.from_string(chorus_ref)
                        run = RunChorusIR(name=run_ref.name, version=run_ref.version)
                    else:
                        run = RunChorusIR(name="", version="")
                elif key == "stages":
                    stages = self._build_scena_stages(value)
                elif key == "entry_stage":
                    if isinstance(value, str) and value.strip():
                        entry_stage = value.strip()
                        implicit_entry = False  # Explicit entry_stage
                elif key == "uses":
                    uses = self._build_chorus_uses(value)
                elif key == "metadata":
                    metadata = MetadataIR(values=self.map_fields(value))
                elif key == "use_profile":
                    if isinstance(value, str):
                        profile_refs.append(value)
                elif key == "identity":
                    if isinstance(value, dict):
                        identity = self.map_fields(value)
                elif key == "governance":
                    if isinstance(value, dict):
                        governance = self.map_fields(value)
                elif key == "compatibility":
                    if isinstance(value, dict):
                        compatibility = self.map_fields(value)
                elif key == "outputs":
                    if isinstance(value, dict):
                        outputs = self.map_fields(value)

        if stages and entry_stage is None:
            entry_stage = next(iter(stages))
            implicit_entry = True  # Inferred first stage as entry

        entry_stage = self._validate_scena_stage_graph(stages=stages, entry_stage=entry_stage)

        # Track block presence (G.2-C): explicit, empty, or implicit
        block_presence = self._determine_scena_block_presence(
            resources=resources,
            providers=providers,
            memory=memory,
            safety=safety,
            ingress=ingress,
            allow=allow,
            deny=deny,
            registry=registry,
            run=run,
            uses=uses,
            metadata=metadata,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
            outputs=outputs,
        )

        extends = None
        extends_ref = ast_scena.get("extends")
        if isinstance(extends_ref, dict) and "name" in extends_ref:
            extends = f"{extends_ref['name']}@{extends_ref.get('version', '')}"
        elif isinstance(extends_ref, str):
            extends = extends_ref

        # J.3: Derive canonical stage order, concurrency determinism score, and replay metadata.
        stage_order, concurrency_determinism, replay_metadata = self._compute_scena_determinism_metadata(stages)

        return ScenaIR(
            name=name_ref.name,
            version=name_ref.version,
            extends=extends,
            resources=resources,
            providers=providers,
            memory=memory,
            safety=safety,
            ingress=ingress,
            allow=allow,
            deny=deny,
            registry=registry,
            run=run,
            stages=stages,
            entry_stage=entry_stage,
            uses=uses,
            metadata=metadata,
            profile_refs=profile_refs,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
            outputs=outputs,
            implicit_entry=implicit_entry,
            block_presence=block_presence,
            stage_order=stage_order,
            concurrency_determinism=concurrency_determinism,
            replay_metadata=replay_metadata,
        )

    def _determine_scena_block_presence(
        self,
        resources: ResourcesIR,
        providers: ProviderConfigIR,
        memory: MemoryConfigIR,
        safety: SafetyConfigIR,
        ingress: IngressIR,
        allow: AllowIR,
        deny: DenyIR,
        registry: RegistryOverlayIR,
        run: RunChorusIR,
        uses: list[DependencyIR],
        metadata: MetadataIR,
        identity: dict[str, ValueIR],
        governance: dict[str, ValueIR],
        compatibility: dict[str, ValueIR],
        outputs: dict[str, ValueIR],
    ) -> dict[str, str]:
        """
        Determine presence status for each scena block.
        
        Returns:
            Dict mapping block name to "explicit", "empty", or "implicit"
        """
        block_presence: dict[str, str] = {}
        
        # Check each block: if it has content, it's explicit; if empty but present, it's empty
        # G.2-C: For now, mark blocks as explicit/implicit based on whether they have content
        # Simplified heuristic: non-empty blocks are explicit, empty blocks are implicit
        
        if resources.categories:
            block_presence["resources"] = "explicit"
        
        if providers.values:
            block_presence["providers"] = "explicit"
        
        if memory.values:
            block_presence["memory"] = "explicit"
        
        if safety.values:
            block_presence["safety"] = "explicit"
        
        if ingress.entries:
            block_presence["ingress"] = "explicit"
        
        if allow.patterns:
            block_presence["allow"] = "explicit"
        
        if deny.patterns:
            block_presence["deny"] = "explicit"
        
        if registry.entries:
            block_presence["registry"] = "explicit"
        
        if run.name:
            block_presence["run"] = "explicit"
        
        if uses:
            block_presence["uses"] = "explicit"
        
        if metadata.values:
            block_presence["metadata"] = "explicit"
        
        if identity:
            block_presence["identity"] = "explicit"
        
        if governance:
            block_presence["governance"] = "explicit"
        
        if compatibility:
            block_presence["compatibility"] = "explicit"
        
        if outputs:
            block_presence["outputs"] = "explicit"
        
        # Mark any missing blocks as "implicit" (using defaults)
        all_block_names = {
            "resources", "providers", "memory", "safety", "ingress",
            "allow", "deny", "registry", "run", "uses", "metadata",
            "identity", "governance", "compatibility", "outputs"
        }
        
        for block_name in all_block_names:
            if block_name not in block_presence:
                block_presence[block_name] = "implicit"
        
        return block_presence

    def _build_scena_stages(self, ast_stages: Any) -> dict[str, StageIR]:
        """Build deterministic scena stage graph from AST-like data."""
        if not isinstance(ast_stages, list):
            return {}

        stage_rows: list[dict[str, Any]] = []
        for index, raw in enumerate(ast_stages):
            if not isinstance(raw, dict):
                continue
            stage_data = raw.get("stage") if "stage" in raw else raw
            if not isinstance(stage_data, dict):
                continue
            stage_rows.append({
                "_index": index,
                "data": stage_data,
            })

        rows_sorted = sorted(
            stage_rows,
            key=lambda row: (
                self._coerce_non_negative_int(row["data"].get("source_order"), default=row["_index"]),
                str(row["data"].get("name") or ""),
            ),
        )

        stage_ids_seen: set[str] = set()
        stage_names_seen: set[str] = set()
        stages: dict[str, StageIR] = {}

        for ordered_index, row in enumerate(rows_sorted):
            data = row["data"]
            source_order = self._coerce_non_negative_int(data.get("source_order"), default=ordered_index)

            # WS6-D D2-L3 (COMMISSION-02 §8, IMP-04): immutable lexical let
            # bindings are constructed here, fail-closed (duplicate names,
            # reserved root names, forward/unknown references, index segments
            # on lexical references and non-finite literals all reject
            # loudly). This supersedes the L1 blanket binding gate.
            stage_name_for_gate = str(data.get("name") or "").strip()
            binding_decls = self._build_stage_bindings(
                data.get("binding_decls"),
                stage_name=stage_name_for_gate,
            )
            # WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): conditionals are
            # constructed here, fail-closed on their typed condition operand
            # and branch statement shapes. This supersedes the L1/L2/L3
            # blanket if/else gate: the D2-L4 runtime contract (Boolean-only
            # conditions, exactly-one-branch execution, no second scheduler)
            # is carried in the runtime pre-pass, evidenced in
            # tests/unit/test_ws6d_d2l4_conditionals.py. A successful parse
            # and lowering still never imply execution authorisation outside
            # the accepted D2-L4 contract (COMMISSION-02 §6.3).

            name = str(data.get("name") or "").strip()
            if not name:
                raise ValueError("Scena stage requires non-empty name")

            stage_id_raw = data.get("id")
            stage_id = str(stage_id_raw).strip() if isinstance(stage_id_raw, str) and stage_id_raw.strip() else self._canonical_stage_id(name, source_order)

            if stage_id in stage_ids_seen:
                raise ValueError(f"Duplicate scena stage id: {stage_id}")
            if name in stage_names_seen:
                raise ValueError(f"Duplicate scena stage name: {name}")

            stage_ids_seen.add(stage_id)
            stage_names_seen.add(name)

            # J.3 (4A/4B/4C): explicit stage-level typing anchor. stage_type is
            # set ONLY from an explicit `stage Name : tool/...` anchor; otherwise
            # it defaults to "custom". It is never inferred from invocation kinds.
            explicit_stage_type = data.get("stage_type")
            stage_type = (
                explicit_stage_type.strip()
                if isinstance(explicit_stage_type, str) and explicit_stage_type.strip()
                else "custom"
            )

            # WS-LE LE-M4 (Model A' COMMISSION §14, DARK04): an authored error
            # stage is a governed error-disposition boundary, not an execution
            # body. The runtime error executor dispositions the incoming
            # canonical error through the existing error.* binding and
            # recovery strategy only; it has no invocation loop, so carrying
            # executable statements here would be silently ignored (silent
            # result loss). Fail closed on the raw stage body BEFORE any
            # executable statement is constructed: invocation rows (bare,
            # prefixed, as-block or > parallel), conditionals, for-each
            # statements and with-blocks are all rejected with one typed
            # code. Immutable 'let' bindings (the error.* handler-visible
            # diagnostic surface) and transitions remain the authorised body
            # content.
            if stage_type == "error":
                _disallowed_error_stage_body = self._describe_error_stage_body(data)
                if _disallowed_error_stage_body:
                    raise ValueError(
                        "scena.stage.error_stage_body_disallowed: stage "
                        f"'{name}' is anchored as an error stage (Model A', "
                        "WS-LE LE-M4) and may not carry "
                        f"{_disallowed_error_stage_body}; an error stage body "
                        "admits only immutable 'let' bindings, error-stage "
                        "configuration and transitions"
                    )

            # D2-L4: conditionals are constructed after the stage lexical
            # scope is known — every stage binding is visible to every
            # conditional (the runtime pre-pass evaluates the full stage
            # scope before any conditional; binding_decls and if_statements
            # carry separate source_order counters so in-source interleaving
            # is not reconstructible — the recorded D2-L4 contract).
            name_for_conditionals = str(data.get("name") or "").strip()
            if_statements = self._build_stage_conditionals(
                data.get("if_statements"),
                stage_name=name_for_conditionals,
                visible_bindings=frozenset(binding.name for binding in binding_decls),
                default_kind=explicit_stage_type,
            )

            invocations = self._build_stage_invocations(
                data.get("invocations"),
                stage_name=name,
                default_kind=explicit_stage_type,
            )

            # WS-LE LE-M3: for-each statements are constructed after the
            # stage lexical scope is known — every stage binding is visible
            # to every top-level collection expression (the runtime pre-pass
            # evaluates the full stage scope before any loop; foreach_blocks
            # carry their own source_order counter so in-source interleaving
            # is not reconstructible, mirroring the recorded D2-L4 contract).
            name_for_foreach = str(data.get("name") or "").strip()
            foreach_blocks = self._build_foreach_blocks(
                data.get("foreach_blocks"),
                stage_name=name_for_foreach,
                visible_bindings=frozenset(binding.name for binding in binding_decls),
                default_kind=explicit_stage_type,
            )

            # J.3 (4A/4B): block-level typing anchors `as tool { ... }` are
            # flattened into the stage's invocation list. Invocations inside the
            # block inherit the block type unless they carry an explicit
            # invocation-level prefix.
            as_blocks = data.get("as_blocks") or []
            if isinstance(as_blocks, list):
                for block_data in as_blocks:
                    if not isinstance(block_data, dict):
                        continue
                    block_type = block_data.get("block_type")
                    if not isinstance(block_type, str) or not block_type.strip():
                        continue
                    invocations.extend(
                        self._build_stage_invocations(
                            block_data.get("invocations"),
                            stage_name=name,
                            default_kind=block_type.strip(),
                        )
                    )
            invocations = sorted(
                invocations,
                key=lambda item: (item.source_order, item.kind, item.target),
            )

            raw_transitions = self._build_stage_transitions(data.get("transitions"), stage_name=name)

            governance_data = data.get("governance")
            governance: StageGovernanceIR | None = None
            if isinstance(governance_data, dict):
                governance = StageGovernanceIR(metadata=self.map_fields(governance_data))

            # G.2.4: Goto-elision logic
            # If stage has NO explicit transitions and is NOT final, apply elision
            is_final_stage = (ordered_index == len(rows_sorted) - 1)
            implicit_next = (len(raw_transitions) == 0 and not is_final_stage)
            
            # G.2-C: Detect implicit transitions
            # - implicit_when_true: single "when true" condition
            # - implicit_error_fallback: no explicit on_error (would fall through)
            # - implicit_self_loop: transition to itself with no side effects (rare)
            
            implicit_when_true = self._detect_implicit_when_true(raw_transitions)
            implicit_error_fallback = self._detect_implicit_error_fallback(raw_transitions)
            implicit_self_loop = self._detect_implicit_self_loop(raw_transitions, stage_name=name)
            
            # Store original transition count for verification
            original_transitions_count = len(raw_transitions)
            
            # For implicit_next stages, keep transitions empty (implicit goto to next)
            # For explicit stages, keep transitions as-is
            final_transitions = [] if implicit_next else raw_transitions

            # G.3: Extract parallel, wait, aggregate qualifiers
            parallel_mode, parallel_actions, timeout_ms, timeout_mode, parallel_strategy = self._extract_parallel_qualifier(data)
            # Invocations in a parallel block belong exclusively to
            # ``parallel_actions``; do not also expose them as regular actions.
            if parallel_mode and parallel_actions:
                invocations = []
            wait_for = self._extract_wait_qualifier(data)
            aggregate_mode = self._extract_aggregate_qualifier(data)
            # RC-WS4-6: Level-S timeout authoring on > wait / > aggregate.
            # Falls back to the qualifier-carried timeout only when the parallel
            # extraction produced none; reuses the existing StageIR fields.
            if timeout_ms is None:
                level_s_timeout_ms, level_s_timeout_mode = self._extract_level_s_timeout(data)
                if level_s_timeout_ms is not None:
                    timeout_ms = level_s_timeout_ms
                    timeout_mode = level_s_timeout_mode
            # RC-FCP-1: Level-S aggregate strategy authoring on > aggregate.
            # Same fallback discipline: only when the parallel extraction
            # produced no strategy; reuses the existing StageIR field.
            if parallel_strategy is None:
                level_s_strategy = self._extract_level_s_strategy(data)
                if level_s_strategy is not None:
                    parallel_strategy = level_s_strategy
            # J.3: Extract barrier and deterministic qualifiers
            barrier_stages = self._extract_barrier_qualifier(data)
            deterministic = self._extract_deterministic_qualifier(data)
            
            # G.4: Extract with-blocks
            with_blocks = self._extract_with_blocks(data, stage_name=name)

            stages[stage_id] = StageIR(
                id=stage_id,
                name=name,
                invocations=invocations,
                transitions=final_transitions,
                governance=governance,
                source_order=source_order,
                implicit_next=implicit_next,
                original_transitions_count=original_transitions_count,
                implicit_when_true=implicit_when_true,
                implicit_error_fallback=implicit_error_fallback,
                implicit_self_loop=implicit_self_loop,
                parallel_mode=parallel_mode,
                parallel_actions=parallel_actions,
                wait_for=wait_for,
                aggregate_mode=aggregate_mode,
                with_blocks=with_blocks,
                timeout_ms=timeout_ms,
                timeout_mode=timeout_mode,
                seq=ordered_index,
                parallel_strategy=parallel_strategy,
                deterministic=deterministic,
                barrier_stages=barrier_stages,
                stage_type=stage_type,
                binding_decls=binding_decls,
                if_statements=if_statements,
                foreach_blocks=foreach_blocks,
            )

        # J.3: Post-process determinism metadata (canonical order + dependency edges)
        self._finalize_stage_determinism(stages)

        return stages

    def _finalize_stage_determinism(self, stages: dict[str, StageIR]) -> None:
        """
        J.3: Populate canonical topological order and typed dependency edges.

        - ``dependency_edges`` is populated from ``> wait`` and ``> barrier``
          (both barrier semantics, ORD-13…ORD-16).
        - ``canonical_order`` is a deterministic topological sort of the
          dependency graph with stable tie-break by declared sequence number
          (ORD-20, ORD-21).
        """
        if not stages:
            return

        id_by_name = {stage.name: stage_id for stage_id, stage in stages.items()}

        # Populate typed dependency edges from wait_for + barrier stages.
        for stage in stages.values():
            edges: list[DependencyEdgeIR] = []
            seen: set[str] = set()
            for target_name in list(stage.wait_for) + list(stage.barrier_stages):
                if target_name in seen:
                    continue
                seen.add(target_name)
                edges.append(
                    DependencyEdgeIR(
                        target_stage=target_name,
                        seq=len(edges),
                        barrier=True,
                        source_order=len(edges),
                    )
                )
            stage.dependency_edges = edges

        # Deterministic topological sort (Kahn's algorithm, stable tie-break by seq).
        order = self._compute_canonical_stage_order(stages, id_by_name=id_by_name)
        for index, stage_id in enumerate(order):
            stages[stage_id].canonical_order = index

    def _compute_canonical_stage_order(
        self,
        stages: dict[str, StageIR],
        *,
        id_by_name: dict[str, str],
    ) -> list[str]:
        """
        J.3: Deterministic topological order of the stage dependency graph.

        Uses Kahn's algorithm with a stable tie-break by declared sequence
        number (``seq``) so the order is identical on every run and Python
        version (ORD-20, ORD-21).
        """
        import heapq

        # Build adjacency: stage_id -> set of stage_ids it depends on (must precede it).
        dependents: dict[str, set[str]] = {sid: set() for sid in stages}
        in_degree: dict[str, int] = {sid: 0 for sid in stages}

        for stage_id, stage in stages.items():
            for edge in stage.dependency_edges:
                dep_id = id_by_name.get(edge.target_stage)
                if dep_id is None or dep_id == stage_id:
                    continue
                if dep_id not in dependents[stage_id]:
                    dependents[stage_id].add(dep_id)
                    in_degree[stage_id] += 1

        # Min-heap keyed by (seq, stage_id) for a stable, deterministic order.
        ready: list[tuple[int, str]] = [
            (stages[sid].seq, sid) for sid, deg in in_degree.items() if deg == 0
        ]
        heapq.heapify(ready)

        result: list[str] = []
        while ready:
            _, stage_id = heapq.heappop(ready)
            result.append(stage_id)
            for other_id, deps in dependents.items():
                if stage_id in deps:
                    deps.discard(stage_id)
                    in_degree[other_id] -= 1
                    if in_degree[other_id] == 0:
                        heapq.heappush(ready, (stages[other_id].seq, other_id))

        # If a cycle exists, fall back to declared order for the remaining nodes.
        if len(result) < len(stages):
            remaining = sorted(
                (sid for sid in stages if sid not in result),
                key=lambda sid: (stages[sid].seq, sid),
            )
            result.extend(remaining)

        return result

    def _compute_scena_determinism_metadata(
        self, stages: dict[str, StageIR]
    ) -> tuple[list[str], ConcurrencyDeterminismIR, dict[str, ValueIR]]:
        """
        J.3: Derive canonical stage order, concurrency determinism score, and replay metadata.

        - ``stage_order`` is the canonical topological order (ORD-20), stable across runs.
        - ``concurrency_determinism`` carries the SC-1…SC-7 scoring metadata.
        - ``replay_metadata`` carries RPL-1…RPL-8 replay/drift expectations.
        """
        if not stages:
            return [], ConcurrencyDeterminismIR(), {}

        # Canonical stage order (ORD-20): stable topological order by canonical_order, then seq.
        stage_order = [
            sid
            for sid, _ in sorted(
                stages.items(),
                key=lambda kv: (kv[1].canonical_order, kv[1].seq, kv[0]),
            )
        ]

        has_parallel = any(s.parallel_mode for s in stages.values())
        has_barrier = any(s.barrier_stages or s.wait_for for s in stages.values())
        has_deterministic = any(s.deterministic for s in stages.values())
        has_aggregate = any(s.aggregate_mode for s in stages.values())

        score = 1.0
        violations: list[str] = []
        if has_parallel and not has_deterministic:
            score -= 0.2
            violations.append("parallel_without_deterministic_assertion")
        if has_aggregate:
            score -= 0.1
        score = round(max(0.0, min(1.0, score)), 3)

        concurrency_determinism = ConcurrencyDeterminismIR(
            expected_runs=1,
            expected_unique_hashes=1,
            determinism_score=score,
            violations=violations,
        )

        replay_metadata: dict[str, ValueIR] = {
            "stage_order": ListIR(items=[StringIR(value=sid) for sid in stage_order]),
            "determinism_score": NumberIR(value=score),
            "has_parallel": BooleanIR(value=has_parallel),
            "has_barrier": BooleanIR(value=has_barrier),
            "has_deterministic": BooleanIR(value=has_deterministic),
        }

        return stage_order, concurrency_determinism, replay_metadata

    def _build_stage_bindings(
        self,
        binding_decls: Any,
        *,
        stage_name: str,
    ) -> list[BindingDeclIR]:
        """WS6-D D2-L3 (COMMISSION-02 §8, IMP-04): construct the stage's
        immutable lexical binding scope, fail-closed. Delegates to the
        module-level constructor sharing the closed operand-shape contract."""
        return _build_stage_binding_decls(binding_decls, stage_name=stage_name)

    # ------------------------------------------------------------------
    # WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): conditional execution
    # construction. Fail-closed on the typed condition operand and branch
    # statement shapes; the runtime contract (Boolean-only conditions,
    # exactly-one-branch execution, no second scheduler) is carried by the
    # stage-executor conditional pre-pass.
    # ------------------------------------------------------------------

    def _build_stage_conditionals(
        self,
        if_statements: Any,
        *,
        stage_name: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
    ) -> list[ConditionalIR]:
        """Construct a stage's conditional statements, fail-closed.

        ``visible_bindings`` are the stage-scope lexical names visible to
        every top-level condition (the runtime pre-pass evaluates the full
        stage scope before any conditional). Empty input yields an empty
        list so conditional-free stages keep their exact prior shape.
        """
        if if_statements is None:
            return []
        if not isinstance(if_statements, list):
            raise ValueError(
                f"Stage '{stage_name}' if_statements must be a list of "
                f"conditional statements, got {type(if_statements).__name__}"
            )
        return [
            self._build_conditional(
                raw,
                stage_name=stage_name,
                conditional_path=f"if[{index}]",
                visible_bindings=visible_bindings,
                default_kind=default_kind,
                source_default=index,
            )
            for index, raw in enumerate(if_statements)
        ]

    # ------------------------------------------------------------------
    # WS-LE LE-M3 (COMMISSION §11): bounded for-each iteration statements.
    # Constructed fail-closed on their typed collection operand, binding
    # names and body statement shapes. The loop body is NOT a stage scope:
    # it is an immutable child lexical scope created per iteration at
    # runtime, so a define inside a loop body is rejected at IR construction
    # (the recorded branch_publication_rejected precedent extended to loop
    # bodies — publication is stage-level in the commissioned minimum).
    # Loop bodies admit invocations, bindings and nested for-each statements
    # only (grammar-fail-closed; other statement kinds are rejected here as
    # malformed loop statements).
    # ------------------------------------------------------------------

    def _build_foreach_blocks(
        self,
        foreach_blocks: Any,
        *,
        stage_name: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
    ) -> list[ForEachIR]:
        """Construct a stage's for-each statements, fail-closed.

        ``visible_bindings`` are the stage-scope lexical names visible to
        every top-level collection expression (the runtime pre-pass
        evaluates the collection against the stage scope before the loop
        runs; the current item is NOT visible to its own collection).
        Empty input yields an empty list so foreach-free stages keep their
        exact prior shape.
        """
        if foreach_blocks is None:
            return []
        if not isinstance(foreach_blocks, list):
            raise ValueError(
                f"Stage '{stage_name}' foreach_blocks must be a list of "
                f"for-each statements, got {type(foreach_blocks).__name__}"
            )
        return [
            self._build_foreach_statement(
                raw,
                stage_name=stage_name,
                foreach_path=f"foreach[{index}]",
                visible_bindings=visible_bindings,
                default_kind=default_kind,
                source_default=index,
            )
            for index, raw in enumerate(foreach_blocks)
        ]

    def _build_foreach_statement(
        self,
        raw: Any,
        *,
        stage_name: str,
        foreach_path: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
        source_default: int,
    ) -> ForEachIR:
        """Construct one for-each statement, recursively validating its typed
        collection operand and body statement list."""
        if not isinstance(raw, dict) or raw.get("type") != "foreach_block":
            declared_type = (
                repr(raw.get("type"))
                if isinstance(raw, dict)
                else type(raw).__name__
            )
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' is a "
                "malformed for-each statement (expected type "
                f"'foreach_block', got {declared_type})"
            )
        item_name = raw.get("item_name")
        self._validate_loop_binding_name(
            item_name,
            stage_name=stage_name,
            foreach_path=foreach_path,
            what="current-item",
        )
        ordinal_name = raw.get("ordinal_name")
        if ordinal_name is not None:
            self._validate_loop_binding_name(
                ordinal_name,
                stage_name=stage_name,
                foreach_path=foreach_path,
                what="ordinal",
            )
            if ordinal_name == item_name:
                raise ValueError(
                    f"Stage '{stage_name}' for-each '{foreach_path}' binds "
                    f"the current item and the ordinal to the same name "
                    f"'{item_name}'; the two loop bindings must be distinct"
                )
        collection = raw.get("collection")
        if not isinstance(collection, dict):
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' must carry "
                "a typed collection operand, got "
                f"{type(collection).__name__}"
            )
        _validate_condition_operand_dict(
            collection,
            stage_name=stage_name,
            conditional_path=f"{foreach_path}.collection",
        )
        _classify_conditional_references(
            collection,
            stage_name=stage_name,
            conditional_path=f"{foreach_path}.collection",
            what="collection",
            visible_bindings=visible_bindings,
        )
        # Loop-body scope: the stage bindings plus the immutable per-iteration
        # item (and ordinal) bindings. Body bindings declared before a nested
        # statement's walk point are visible to it (lazy evaluation mirrors
        # the branch-scope visibility contract).
        loop_bindings = frozenset(
            {
                *visible_bindings,
                item_name,
                *(
                    (ordinal_name,)
                    if ordinal_name
                    else ()
                ),
            }
        )
        body = self._build_foreach_statements(
            raw.get("body"),
            stage_name=stage_name,
            foreach_path=foreach_path,
            visible_bindings=loop_bindings,
            default_kind=default_kind,
        )
        source_order = self._coerce_non_negative_int(
            raw.get("source_order"), default=source_default
        )
        return ForEachIR(
            item_name=item_name,
            collection=copy.deepcopy(collection),
            body=body,
            ordinal_name=ordinal_name,
            source_order=source_order,
        )

    def _validate_loop_binding_name(
        self,
        name: Any,
        *,
        stage_name: str,
        foreach_path: str,
        what: str,
    ) -> str:
        if not isinstance(name, str) or not name.strip():
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' carries a "
                f"{what} binding with an empty name"
            )
        binding_name = name.strip()
        if binding_name in WS3_BINDING_ROOT_NAMES:
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' binds the "
                f"{what} to '{binding_name}', which collides with a reserved "
                "WS-3 reference root (namespace separation, COMMISSION-02 "
                "§5.4); loop bindings must not shadow: "
                + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
            )
        if binding_name.startswith("__"):
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' binds the "
                f"{what} to '{binding_name}', which uses the reserved runtime "
                "'__' name prefix; reserved runtime channels are not "
                "author-addressable"
            )
        return binding_name

    def _build_foreach_statements(
        self,
        statements: Any,
        *,
        stage_name: str,
        foreach_path: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
    ) -> list[BindingDeclIR | InvocationIR | ForEachIR]:
        """Construct one loop body's in-source-order statement list.

        Loop scope = enclosing scope ∪ the immutable per-iteration item (and
        ordinal) bindings ∪ bindings declared so far in this body; nested
        statements see the body bindings declared before their walk point.
        Admitted statements: binding declarations, invocation rows and nested
        for-each statements. Conditionals, transitions, with/as blocks and
        goto/when/on_error are excluded at grammar level and rejected here as
        malformed loop statements.
        """
        if not isinstance(statements, list):
            raise ValueError(
                f"Stage '{stage_name}' for-each '{foreach_path}' body must "
                f"be a list of statements, got {type(statements).__name__}"
            )
        out: list[BindingDeclIR | InvocationIR | ForEachIR] = []
        # Body-scope bindings declared so far (name -> source_order).
        declared: dict[str, int] = {}
        for raw in statements:
            if not isinstance(raw, dict):
                raise ValueError(
                    f"Stage '{stage_name}' for-each '{foreach_path}' body "
                    f"carries a non-dict statement ({type(raw).__name__})"
                )
            stmt_type = raw.get("type")
            if stmt_type == "binding_decl":
                # WS-LE LE-M3: publication is stage-level in the commissioned
                # minimum. A define inside a loop body would publish into the
                # execution namespace once per iteration without a
                # deterministic single-assignment identity, so it is rejected
                # at IR construction with a typed code (the recorded
                # definition.branch_publication_rejected precedent extended
                # to loop bodies). Loop/lexical-scoped publication remains a
                # recorded successor dependency, not a silent degradation.
                if raw.get("kind", "let") == "define":
                    raise ValueError(
                        f"definition.loop_publication_rejected: 'define' in "
                        f"stage '{stage_name}' for-each '{foreach_path}' body "
                        "is not authorised — publication is stage-level in "
                        "the commissioned minimum (WS-LE LE-M2/LE-M3); use "
                        "'let' for loop-local bindings or hoist the define "
                        "to the stage body"
                    )
                decl = _build_branch_binding_decl(
                    raw,
                    stage_name=stage_name,
                    conditional_path=f"{foreach_path}.body",
                    visible_bindings=visible_bindings,
                    declared=declared,
                )
                out.append(decl)
                declared[decl.name] = decl.source_order
            elif stmt_type == "foreach_block":
                nested_index = sum(
                    1 for stmt in out if isinstance(stmt, ForEachIR)
                )
                out.append(
                    self._build_foreach_statement(
                        raw,
                        stage_name=stage_name,
                        foreach_path=f"{foreach_path}.body.foreach[{nested_index}]",
                        visible_bindings=frozenset({*visible_bindings, *declared}),
                        default_kind=default_kind,
                        source_default=nested_index,
                    )
                )
            elif "target" in raw:
                # Invocation row (implicit CapitalCase or explicitly prefixed
                # kind). Built through the shared stage-invocation constructor
                # so kind anchoring, DSL-name mapping and alias carriage are
                # byte-identical with stage-level and branch rows.
                out.extend(
                    self._build_stage_invocations(
                        [raw],
                        stage_name=stage_name,
                        default_kind=default_kind,
                    )
                )
            else:
                raise ValueError(
                    f"Stage '{stage_name}' for-each '{foreach_path}' body "
                    f"carries an unsupported statement (type {stmt_type!r}, "
                    f"keys {sorted(raw)}); loop bodies admit only bindings, "
                    "invocations and nested for-each statements (WS-LE LE-M3)"
                )
        return out

    def _build_conditional(
        self,
        raw: Any,
        *,
        stage_name: str,
        conditional_path: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
        source_default: int,
    ) -> ConditionalIR:
        """Construct one conditional statement, recursively validating its
        typed condition operand and both branch statement lists."""
        if not isinstance(raw, dict) or raw.get("type") != "if_statement":
            declared_type = (
                repr(raw.get("type"))
                if isinstance(raw, dict)
                else type(raw).__name__
            )
            raise ValueError(
                f"Stage '{stage_name}' conditional '{conditional_path}' is a "
                "malformed conditional statement (expected type "
                f"'if_statement', got {declared_type})"
            )
        condition = raw.get("condition")
        if not isinstance(condition, dict):
            raise ValueError(
                f"Stage '{stage_name}' conditional '{conditional_path}' must "
                f"carry a typed condition operand, got {type(condition).__name__}"
            )
        _validate_condition_operand_dict(
            condition,
            stage_name=stage_name,
            conditional_path=conditional_path,
        )
        _classify_conditional_references(
            condition,
            stage_name=stage_name,
            conditional_path=conditional_path,
            what="condition",
            visible_bindings=visible_bindings,
        )
        then_statements = self._build_branch_statements(
            raw.get("then_branch"),
            stage_name=stage_name,
            conditional_path=f"{conditional_path}.then",
            visible_bindings=visible_bindings,
            default_kind=default_kind,
        )
        else_raw = raw.get("else_branch")
        else_branch: BranchIR | None = None
        if else_raw is not None:
            else_branch = BranchIR(
                statements=self._build_branch_statements(
                    else_raw,
                    stage_name=stage_name,
                    conditional_path=f"{conditional_path}.else",
                    visible_bindings=visible_bindings,
                    default_kind=default_kind,
                )
            )
        source_order = self._coerce_non_negative_int(
            raw.get("source_order"), default=source_default
        )
        return ConditionalIR(
            condition=copy.deepcopy(condition),
            then_branch=BranchIR(statements=then_statements),
            else_branch=else_branch,
            source_order=source_order,
        )

    def _build_branch_statements(
        self,
        statements: Any,
        *,
        stage_name: str,
        conditional_path: str,
        visible_bindings: frozenset[str],
        default_kind: str | None,
    ) -> list[BindingDeclIR | InvocationIR | ConditionalIR]:
        """Construct one branch's in-source-order statement list.

        Branch scope = enclosing scope ∪ bindings declared so far in this
        branch; nested conditionals see the branch bindings declared before
        their walk point (lazy evaluation mirrors lowering visibility).
        Admitted statements: binding declarations, invocation rows and nested
        conditionals. goto/when/on_error/with/as are excluded at grammar
        level (LANG-D07) and rejected here as malformed branch statements.
        """
        if not isinstance(statements, list):
            raise ValueError(
                f"Stage '{stage_name}' conditional '{conditional_path}' branch "
                f"must be a list of statements, got {type(statements).__name__}"
            )
        out: list[BindingDeclIR | InvocationIR | ConditionalIR] = []
        # Branch-scope bindings declared so far (name -> source_order).
        declared: dict[str, int] = {}
        for raw in statements:
            if not isinstance(raw, dict):
                raise ValueError(
                    f"Stage '{stage_name}' conditional '{conditional_path}' "
                    f"branch carries a non-dict statement ({type(raw).__name__})"
                )
            stmt_type = raw.get("type")
            if stmt_type == "binding_decl":
                decl = _build_branch_binding_decl(
                    raw,
                    stage_name=stage_name,
                    conditional_path=conditional_path,
                    visible_bindings=visible_bindings,
                    declared=declared,
                )
                out.append(decl)
                declared[decl.name] = decl.source_order
            elif stmt_type == "if_statement":
                nested_index = sum(
                    1 for stmt in out if isinstance(stmt, ConditionalIR)
                )
                out.append(
                    self._build_conditional(
                        raw,
                        stage_name=stage_name,
                        conditional_path=f"{conditional_path}.if[{nested_index}]",
                        visible_bindings=frozenset({*visible_bindings, *declared}),
                        default_kind=default_kind,
                        source_default=nested_index,
                    )
                )
            elif "target" in raw:
                # Invocation row (implicit CapitalCase or explicitly prefixed
                # kind). Built through the shared stage-invocation constructor
                # so kind anchoring, DSL-name mapping and alias carriage are
                # byte-identical with stage-level rows.
                out.extend(
                    self._build_stage_invocations(
                        [raw],
                        stage_name=stage_name,
                        default_kind=default_kind,
                    )
                )
            else:
                raise ValueError(
                    f"Stage '{stage_name}' conditional '{conditional_path}' "
                    f"branch carries an unsupported statement (type "
                    f"{stmt_type!r}, keys {sorted(raw)}); branch bodies admit "
                    "only bindings, invocations and nested conditionals "
                    "(LANG-D07)"
                )
        return out

    def _build_stage_invocations(
        self,
        raw_invocations: Any,
        *,
        stage_name: str,
        default_kind: str | None = None,
    ) -> list[InvocationIR]:
        if not isinstance(raw_invocations, list):
            return []

        rows: list[InvocationIR] = []
        for index, raw in enumerate(raw_invocations):
            if not isinstance(raw, dict):
                continue

            kind = raw.get("kind")
            if kind is None:
                # J.3 (4A/4C): implicit CapitalCase invocation. Resolve via
                # block type -> stage type (explicit anchor only) -> error.
                # No inference from invocation names is ever performed.
                if default_kind is not None:
                    kind = default_kind
                else:
                    raise ValueError(
                        f"Invocation in stage '{stage_name}' has no explicit type anchor "
                        "(no invocation prefix, no block type, no stage type)"
                    )
            if kind not in {"tool", "persona", "cluster", "memory", "custom"}:
                raise ValueError(f"Invalid invocation kind for stage '{stage_name}': {kind!r}")

            target = raw.get("target")
            if not isinstance(target, str) or not target.strip():
                raise ValueError(f"Invocation target must be non-empty for stage '{stage_name}'")
            target = target.strip()

            # J.3 (4A.4/4B.3): separate the DSL surface name from the provider
            # canonical ID. ``dsl_name`` is the CapitalCase DSL name; ``target``
            # is the provider canonical ID. Legacy snake_case DSL keeps
            # ``dsl_name == target`` (deprecated surface, phased out).
            dsl_name = target
            if kind == "tool" and _is_capitalcase_dsl_name(target):
                target = _dsl_name_to_provider_id(target)

            source_order = self._coerce_non_negative_int(raw.get("source_order"), default=index)
            arguments_raw = raw.get("arguments")
            arguments: dict[str, ValueIR]
            if isinstance(arguments_raw, dict):
                arguments = self.map_fields(arguments_raw)
            elif isinstance(arguments_raw, list):
                arguments = self.map_fields(arguments_raw)
            else:
                arguments = {}

            # WS6-C: authored stage-member alias. Carried verbatim; uniqueness
            # and alias/canonical collision are validated by IRValidator.
            alias_raw = raw.get("alias")
            if alias_raw is not None and (not isinstance(alias_raw, str) or not alias_raw.strip()):
                raise ValueError(f"Invocation alias must be a non-empty string for stage '{stage_name}'")
            alias = alias_raw.strip() if isinstance(alias_raw, str) else None

            rows.append(
                InvocationIR(
                    kind=cast(Literal["tool", "persona", "cluster", "memory", "custom"], kind),
                    target=target,
                    dsl_name=dsl_name,
                    alias=alias,
                    arguments=arguments,
                    source_order=source_order,
                )
            )

        return sorted(rows, key=lambda item: (item.source_order, item.kind, item.target))

    def _build_stage_transitions(self, raw_transitions: Any, *, stage_name: str) -> list[TransitionIR]:
        if not isinstance(raw_transitions, list):
            return []

        rows: list[TransitionIR] = []
        for index, raw in enumerate(raw_transitions):
            if not isinstance(raw, dict):
                continue

            kind = raw.get("kind")
            if kind not in {"goto", "when", "on_error"}:
                raise ValueError(f"Invalid transition kind for stage '{stage_name}': {kind!r}")

            raw_target = raw.get("target_stage", raw.get("target"))
            if not isinstance(raw_target, str) or not raw_target.strip():
                raise ValueError(f"Transition target_stage must be non-empty for stage '{stage_name}'")

            predicate_raw = raw.get("predicate")
            predicate = predicate_raw if isinstance(predicate_raw, str) else None
            source_order = self._coerce_non_negative_int(raw.get("source_order"), default=index)

            rows.append(
                TransitionIR(
                    kind=kind,
                    target_stage=raw_target.strip(),
                    predicate=predicate,
                    source_order=source_order,
                )
            )

        return sorted(rows, key=lambda item: (item.source_order, item.target_stage))

    def _validate_scena_stage_graph(
        self,
        *,
        stages: dict[str, StageIR],
        entry_stage: str | None,
    ) -> str | None:
        if not stages:
            if entry_stage is not None:
                raise ValueError("entry_stage must be None when scena has no stages")
            return None

        if entry_stage is None:
            raise ValueError("entry_stage must be provided when scena stages are declared")

        stage_id_by_name = {stage.name: stage.id for stage in stages.values()}
        if entry_stage not in stages and entry_stage not in stage_id_by_name:
            raise ValueError(f"entry_stage references unknown stage: {entry_stage}")

        normalized_entry_stage = entry_stage if entry_stage in stages else stage_id_by_name[entry_stage]

        for stage in stages.values():
            for transition in stage.transitions:
                target_id = transition.target_stage
                if target_id in stages:
                    continue
                if target_id in stage_id_by_name:
                    transition.target_stage = stage_id_by_name[target_id]
                    continue
                # If there's an extends clause, the target might exist in the parent.
                # Validation will be fully completed after ScenaMerger runs.
                continue

        return normalized_entry_stage

    def _canonical_stage_id(self, name: str, source_order: int) -> str:
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", name.strip()).strip("_").lower()
        if not slug:
            slug = "stage"
        return f"{slug}__{source_order}"

    def _coerce_non_negative_int(self, value: Any, *, default: int) -> int:
        if isinstance(value, bool):
            return default
        if isinstance(value, int):
            return value if value >= 0 else default
        return default

    def _detect_implicit_when_true(self, transitions: list[TransitionIR]) -> bool:
        """
        Detect if stage has a single "when true" transition (tautologically true condition).
        
        G.2-C: Mark as implicit if there's exactly one "when" transition with predicate "true".
        """
        when_transitions = [t for t in transitions if t.kind == "when"]
        if len(when_transitions) != 1:
            return False
        
        when_trans = when_transitions[0]
        # Check if predicate is "true" (case-insensitive)
        return when_trans.predicate is not None and when_trans.predicate.strip().lower() == "true"

    def _detect_implicit_error_fallback(self, transitions: list[TransitionIR]) -> bool:
        """
        Detect if stage has no explicit "on_error" transition.
        
        G.2-C: If there's no on_error, would fall through to implicit global error handler.
        """
        error_transitions = [t for t in transitions if t.kind == "on_error"]
        return len(error_transitions) == 0

    def _detect_implicit_self_loop(self, transitions: list[TransitionIR], *, stage_name: str) -> bool:
        """
        Detect if stage has a transition to itself (rare case).
        
        G.2-C: Mark as implicit_self_loop if a transition targets the same stage.
        Note: This is uncommon and typically indicates a retry loop.
        """
        for trans in transitions:
            # Check if transition target matches current stage name
            # Note: At this point, targets are stage names (not yet resolved to IDs)
            if trans.target_stage == stage_name:
                return True
        return False

    def _describe_error_stage_body(self, stage_data: dict[str, Any]) -> str:
        """WS-LE LE-M4 (Model A' COMMISSION §14, DARK04): describe which
        executable statement kinds a raw error-stage body carries, for the
        fail-closed ``scena.stage.error_stage_body_disallowed`` message.
        Returns an empty string when the body admits only the authorised
        content (let bindings, transitions, configuration)."""
        disallowed: list[str] = []
        raw_invocations = stage_data.get("invocations")
        if isinstance(raw_invocations, list) and any(
            isinstance(row, dict) for row in raw_invocations
        ):
            disallowed.append("invocation rows")
        raw_as_blocks = stage_data.get("as_blocks")
        if isinstance(raw_as_blocks, list) and any(
            isinstance(block, dict) and (block.get("invocations") or [])
            for block in raw_as_blocks
        ):
            disallowed.append("invocation rows")
        raw_qualifier = stage_data.get("qualifier")
        if (
            isinstance(raw_qualifier, dict)
            and raw_qualifier.get("type") == "parallel"
            and (raw_qualifier.get("invocations") or [])
        ):
            disallowed.append("> parallel invocation rows")
        raw_if_statements = stage_data.get("if_statements")
        if isinstance(raw_if_statements, list) and raw_if_statements:
            disallowed.append("conditional statements")
        raw_foreach_blocks = stage_data.get("foreach_blocks")
        if isinstance(raw_foreach_blocks, list) and raw_foreach_blocks:
            disallowed.append("for-each statements")
        raw_with_blocks = stage_data.get("with_blocks")
        if isinstance(raw_with_blocks, list) and raw_with_blocks:
            disallowed.append("with-blocks")
        return ", ".join(disallowed)

    def _extract_parallel_qualifier(self, stage_data: dict[str, Any]) -> tuple[bool, list[InvocationIR], int | None, str | None, str | None]:
        """
        G.3/G.5/J.3: Extract parallel qualifier, timeout, and strategy from stage data.
        
        Returns: (parallel_mode, parallel_actions, timeout_ms, timeout_mode, strategy)
        - parallel_mode: True if stage has > parallel qualifier
        - parallel_actions: list of invocations from > parallel {...} block
        - timeout_ms: Timeout in milliseconds (G.5) or None
        - timeout_mode: Timeout mode "continue", "partial", "freeze" (G.5) or None
        - strategy: concurrency strategy name from `> parallel strategy <name>` (J.3) or None
        
        NOTE: Due to parser grammar constraints, when stage body is optional,
        invocations in `> parallel { ... }` may be parsed into either:
        1. qualifier.invocations (ideal), OR
        2. stage_data['invocations'] (workaround)
        
        This method checks both locations for parallel mode detection.
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return False, [], None, None, None
        
        if qualifier.get("type") != "parallel":
            return False, [], None, None, None
        
        # Parallel mode is enabled
        parallel_mode = True
        
        # G.5: Extract timeout information if present
        timeout_ms = qualifier.get("timeout_ms")
        timeout_mode = qualifier.get("timeout_mode")
        
        # J.3: Extract concurrency strategy name if present
        strategy = qualifier.get("strategy")
        if not isinstance(strategy, str) or not strategy.strip():
            strategy = None
        else:
            strategy = strategy.strip()
        
        # Try to get invocations from qualifier first (ideal case)
        parallel_invocations = qualifier.get("invocations")
        if parallel_invocations:
            invocations = self._build_stage_invocations(parallel_invocations, stage_name=stage_data.get("name", ""))
            return parallel_mode, invocations, timeout_ms, timeout_mode, strategy
        
        # Fallback: check if invocations ended up in stage body instead
        # This handles the case where `> parallel { tool X }` parses as:
        # - qualifier with type="parallel" but no invocations list
        # - stage_data['invocations'] contains the tools
        body_invocations = stage_data.get("invocations") or []
        if body_invocations:
            # Use body invocations as parallel actions (they were meant for > parallel block)
            invocations = self._build_stage_invocations(body_invocations, stage_name=stage_data.get("name", ""))
            return parallel_mode, invocations, timeout_ms, timeout_mode, strategy
        
        # Parallel mode without any invocations (just `> parallel` qualifier)
        return parallel_mode, [], timeout_ms, timeout_mode, strategy

    def _extract_barrier_qualifier(self, stage_data: dict[str, Any]) -> list[str]:
        """
        J.3: Extract barrier qualifier from stage data.
        
        Returns: list of stage names to barrier on (> barrier A, B)
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return []
        if qualifier.get("type") != "barrier":
            return []
        stage = qualifier.get("stage")
        if not isinstance(stage, str) or not stage.strip():
            return []
        return [stage.strip()]

    def _extract_deterministic_qualifier(self, stage_data: dict[str, Any]) -> bool:
        """
        J.3: Extract deterministic qualifier from stage data.
        
        Returns: True if stage has > deterministic qualifier
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return False
        return qualifier.get("type") == "deterministic"

    def _extract_wait_qualifier(self, stage_data: dict[str, Any]) -> list[str]:
        """
        G.3: Extract wait qualifier from stage data.
        
        Returns: list of stage names to wait for (> wait A, B, C)
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return []
        
        if qualifier.get("type") != "wait":
            return []
        
        wait_stages = qualifier.get("stages") or []
        if not isinstance(wait_stages, list):
            return []
        
        # Extract stage names (filter out non-strings)
        stage_names = [str(s).strip() for s in wait_stages if isinstance(s, str) and s.strip()]
        return stage_names

    def _extract_aggregate_qualifier(self, stage_data: dict[str, Any]) -> bool:
        """
        G.3: Extract aggregate qualifier from stage data.
        
        Returns: True if stage has > aggregate qualifier
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return False
        
        return qualifier.get("type") == "aggregate"

    def _extract_level_s_timeout(self, stage_data: dict[str, Any]) -> tuple[int | None, str | None]:
        """
        RC-WS4-6: Extract Level-S timeout from > wait / > aggregate qualifiers.

        Returns: (timeout_ms, timeout_mode)
        - timeout_ms: Timeout in milliseconds, or None when not authored
        - timeout_mode: "continue", "partial", "freeze", or None

        Consumes the existing qualifier-carried timeout fields; introduces no
        new EffectiveIR schema.
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return None, None
        if qualifier.get("type") not in ("wait", "aggregate"):
            return None, None

        timeout_ms = qualifier.get("timeout_ms")
        if not isinstance(timeout_ms, int) or timeout_ms <= 0:
            return None, None

        timeout_mode = qualifier.get("timeout_mode")
        if not isinstance(timeout_mode, str) or timeout_mode not in ("continue", "partial", "freeze"):
            timeout_mode = None
        return timeout_ms, timeout_mode

    def _extract_level_s_strategy(self, stage_data: dict[str, Any]) -> str | None:
        """
        RC-FCP-1: Extract Level-S strategy from the > aggregate qualifier.

        Returns the authored strategy name, or None when not authored. Consumes
        the existing qualifier-carried strategy field; introduces no new
        EffectiveIR schema. The runtime flush locus validates the vocabulary
        (parse_strategy) — extraction stays vocabulary-neutral, exactly as the
        Level-I parallel extraction does.
        """
        qualifier = stage_data.get("qualifier") or {}
        if not isinstance(qualifier, dict):
            return None
        if qualifier.get("type") != "aggregate":
            return None

        strategy = qualifier.get("strategy")
        if not isinstance(strategy, str) or not strategy.strip():
            return None
        return strategy.strip()

    def _extract_with_blocks(self, stage_data: dict[str, Any], *, stage_name: str) -> list:
        """
        G.4: Extract with-blocks from stage data.
        
        Returns: List of WithBlockIR objects
        """
        from chord.ir.types import WithBlockIR
        
        with_blocks_raw = stage_data.get("with_blocks") or []
        if not isinstance(with_blocks_raw, list):
            return []
        
        result: list[WithBlockIR] = []
        for index, block_data in enumerate(with_blocks_raw):
            if not isinstance(block_data, dict):
                continue
            
            block_type = block_data.get("type")
            if block_type != "with_block":
                continue
            
            target = block_data.get("target")
            if not isinstance(target, str) or not target.strip():
                raise ValueError(f"With-block target must be non-empty for stage '{stage_name}'")
            
            # Normalize "all" target
            normalized_target = "_all" if target.lower() == "all" else target
            
            # Extract invocations from the with-block
            invocations_raw = block_data.get("invocations") or []
            invocations = self._build_stage_invocations(invocations_raw, stage_name=stage_name)
            
            source_order = self._coerce_non_negative_int(block_data.get("source_order"), default=index)
            
            result.append(WithBlockIR(
                target=normalized_target,
                invocations=invocations,
                source_order=source_order,
            ))
        
        return result

    def _build_chorus_assemblies(self, ast_assemblies: Any) -> dict[str, AssemblyRefIR]:
        """Convert AST assemblies list to dict[alias, AssemblyRefIR]."""
        result: dict[str, AssemblyRefIR] = {}
        if not isinstance(ast_assemblies, list):
            return result
        for entry in ast_assemblies:
            if not isinstance(entry, dict):
                continue
            alias = entry.get("as")
            name_info = entry.get("name") or {}
            if not isinstance(alias, str) or not alias:
                continue
            if not isinstance(name_info, dict):
                continue
            name = name_info.get("name")
            version = name_info.get("version")
            if not name or not version:
                continue
            result[alias] = AssemblyRefIR(alias=alias, name=name, version=version)
        return result

    def _build_chorus_uses(self, ast_uses: Any) -> list[DependencyIR]:
        """Convert AST chorus uses list to list[DependencyIR]."""
        result: list[DependencyIR] = []
        if not isinstance(ast_uses, list):
            return result
        for entry in ast_uses:
            if not isinstance(entry, dict):
                continue
            dep_type = entry.get("type")
            name_info = entry.get("name") or {}
            alias = entry.get("as")
            if not isinstance(dep_type, str) or not dep_type:
                continue
            if not isinstance(name_info, dict):
                continue
            # WS6-D D2-L2 (COMMISSION-02 §7, IMP-02/IMP-03): the predicate
            # filtering and selection-policy carriage runtime contracts are now
            # accepted. Carriage is validated and typed here; evaluation lives
            # in chorais/runtime/uses_resolution.py. Carriage is NOT policy
            # execution — selection-policy execution remains D3-deferred, and
            # ambiguity is never silently resolved (L2-AC06).
            predicate_raw = entry.get("predicate")
            if predicate_raw is not None:
                if not isinstance(predicate_raw, dict):
                    raise ValueError(
                        f"Predicate on uses entry '{alias}' must be a typed "
                        "expression operand dict (literal/reference/expression), "
                        f"got {type(predicate_raw).__name__}"
                    )
                _validate_predicate_operand_dict(predicate_raw, alias)
            select_policy_raw = entry.get("select_policy")
            select_policy: str | None = None
            if select_policy_raw is not None:
                if not isinstance(select_policy_raw, str) or not select_policy_raw.strip():
                    raise ValueError(
                        f"Selection policy on uses entry '{alias}' must be a "
                        "non-empty string literal"
                    )
                select_policy = select_policy_raw.strip()
                _validate_versioned_policy_reference(select_policy, alias)
            name = name_info.get("name")
            version = name_info.get("version")
            if not name or not version or not alias:
                continue
            result.append(DependencyIR(
                dependency_type=dep_type,
                name=name,
                version=version,
                alias=alias,
                predicate=copy.deepcopy(predicate_raw) if predicate_raw is not None else None,
                select_policy=select_policy,
            ))
        return result

    def build_persona_ir(self, ast_persona: dict[str, Any]) -> PersonaIR:
        """
        Convert an AST persona declaration into PersonaIR.

        Supports both the legacy split forms (persona_cognition / persona_config)
        and the unified persona grammar (persona > X@Y { cognition { } config { } ... }).

        For the unified form:
          - imports lowers into PersonaIR.imports (metadata visibility only)
          - uses is a compile-time composition directive: its references are
            recorded and merged into cognition/config during build_file_ir
            (conflicts resolved via persona override semantics -> overrides)
          - inheritance/visibility/capabilities/overrides lower into their
            corresponding PersonaIR fields
        """
        if not isinstance(ast_persona, dict):
            raise ValueError(f"Expected persona AST dict, got {type(ast_persona)}")

        decl_type = ast_persona.get("type")
        if decl_type not in {"persona_cognition", "persona_config", "persona"}:
            raise ValueError(f"Unsupported persona declaration type: {decl_type}")

        try:
            name_ref = self.get_name_version(ast_persona.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Persona declaration missing name/version: {ast_persona}") from exc
        name = name_ref.name
        version = name_ref.version

        if decl_type == "persona":
            body = ast_persona.get("body") or {}
            if not isinstance(body, dict):
                raise ValueError("Unified persona body must be a dict")

            cognition = self.build_persona_fields(body.get("cognition"))
            config = self.build_persona_fields(body.get("config"))
            inheritance = self._persona_refs_block(body.get("inheritance"), "extends")
            visibility = self._persona_visibility_block(body.get("visibility"))
            imports = self._persona_refs_block(body.get("imports"), "persona")
            capabilities = self._persona_capabilities_block(body.get("capabilities"))
            overrides = self._persona_overrides_block(body.get("overrides"))

            uses = body.get("uses")
            if uses:
                self._persona_uses[f"{name}@{version}"] = uses

            # Addendum 7 §1: identity/governance/compatibility are extracted
            # EXCLUSIVELY from config { }; never from cognition { }.
            # Addendum 7 §1 + ruling P-1: profile may come from either block;
            # config wins when both declare it.
            profile = self._extract_profile(config)
            if profile is None:
                profile = self._extract_profile(cognition)
            profile_refs = self._extract_profile_refs(config)
            if not profile_refs:
                profile_refs = self._extract_profile_refs(cognition)
            identity = self._extract_map_block(config, "identity")
            governance = self._extract_map_block(config, "governance")
            compatibility = self._extract_map_block(config, "compatibility")

            return PersonaIR(
                name=name,
                version=version,
                cognition=cognition,
                config=config,
                profile=profile,
                profile_refs=profile_refs,
                identity=identity,
                governance=governance,
                compatibility=compatibility,
                inheritance=inheritance,
                visibility=visibility,
                imports=imports,
                overrides=overrides,
                capabilities=capabilities,
            )

        # Legacy split forms (persona_cognition / persona_config).
        # Addendum 7 §6: emit deterministic deprecation diagnostics at IR level.
        legacy_kind = "cognition" if decl_type == "persona_cognition" else "config"
        self.diagnostics.append({
            "code": "BATCHK-DEP-001",
            "severity": "warning",
            "category": "persona",
            "message": (
                f"persona > {legacy_kind} {name}@{version} is deprecated; "
                f"use unified syntax: "
                f"persona > {name}@{version} {{ cognition {{ ... }} config {{ ... }} }}"
            ),
        })
        fields = self.build_persona_fields(ast_persona.get("body"))
        profile = self._extract_profile(fields)
        profile_refs = self._extract_profile_refs(fields)
        identity = self._extract_map_block(fields, "identity")
        governance = self._extract_map_block(fields, "governance")
        compatibility = self._extract_map_block(fields, "compatibility")
        cognition: dict[str, ValueIR] = {}
        config: dict[str, ValueIR] = {}

        # Preserve cognition/config distinction exactly; no merge in Task 2.
        if decl_type == "persona_cognition":
            cognition = fields
        else:
            config = fields

        return PersonaIR(
            name=name,
            version=version,
            cognition=cognition,
            config=config,
            profile=profile,
            profile_refs=profile_refs,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
        )

    def _persona_refs_block(self, refs: Any, key: str) -> dict[str, ValueIR]:
        """Convert a list of name@version refs into {key: ListIR[StringIR]}."""
        if not refs:
            return {}
        items: list[ValueIR] = []
        if isinstance(refs, list):
            for ref in refs:
                if isinstance(ref, dict):
                    n = self.get_identifier(ref.get("name"))
                    v = self.get_identifier(ref.get("version"))
                    items.append(StringIR(f"{n}@{v}"))
                elif isinstance(ref, str):
                    items.append(StringIR(ref))
        return {key: ListIR(items=items)}

    def _persona_visibility_block(self, vis: Any) -> dict[str, ValueIR]:
        """Convert a visibility map (e.g. {scope: public}) into dict[str, ValueIR]."""
        if not isinstance(vis, dict):
            return {}
        return {k: self.convert_value(v) for k, v in vis.items()}

    def _persona_capabilities_block(self, caps: Any) -> dict[str, ValueIR]:
        """Convert a capabilities list into {requires: ListIR[StringIR]}."""
        if not caps:
            return {}
        items: list[ValueIR] = []
        if isinstance(caps, list):
            for c in caps:
                if isinstance(c, str):
                    items.append(StringIR(c))
        return {"requires": ListIR(items=items)}

    def _persona_overrides_block(self, overrides: Any) -> dict[str, ValueIR]:
        """Convert an overrides list of {ref: map} into dict[str, ValueIR]."""
        if not overrides:
            return {}
        result: dict[str, ValueIR] = {}
        if isinstance(overrides, list):
            for entry in overrides:
                if isinstance(entry, dict):
                    for ref, mv in entry.items():
                        result[ref] = self.convert_value(mv)
        return result

    def _resolve_persona_uses(self, personas: dict[str, PersonaIR]) -> None:
        """Resolve compile-time `uses` composition directives by merging.

        Addendum 7 §5: merge is TRANSITIVE (A uses B and B uses C → A receives
        merged(B, C)) and ORDERED (personas resolve in declaration order; within
        a uses block, cognition refs merge before config refs, each in source
        order — the deterministic reading of the grammar's grouped visitor
        output). Addendum 7 §3: on conflict the caller's explicit declaration
        wins and the conflict is recorded under the reserved namespace
        ``overrides["_conflicts"]`` (never raised). Referenced personas are
        fully resolved before merging, so referenced cognition/config is the
        ref's resolved (transitive) form. Cycle-break is deterministic: a
        persona already in the resolution stack is not re-entered.
        """
        resolved: set[str] = set()
        in_progress: set[str] = set()
        for key in self._persona_uses:  # insertion order == declaration order
            self._resolve_persona_uses_for(key, personas, resolved, in_progress)

    def _resolve_persona_uses_for(
        self,
        key: str,
        personas: dict[str, PersonaIR],
        resolved: set[str],
        in_progress: set[str],
    ) -> None:
        """Resolve one persona's uses directives (memoized, cycle-safe)."""
        if key in resolved or key not in self._persona_uses:
            return
        if key in in_progress:
            return  # deterministic cycle break
        in_progress.add(key)
        try:
            uses = self._persona_uses[key]
            persona = personas.get(key)
            if persona is None:
                return

            # Resolve referenced personas first (Addendum 7 §5 transitivity).
            for ref in uses.get("cognition") or []:
                self._resolve_persona_uses_for(ref, personas, resolved, in_progress)
            for ref in uses.get("config") or []:
                self._resolve_persona_uses_for(ref, personas, resolved, in_progress)

            cognition = dict(persona.cognition)
            config = dict(persona.config)
            overrides = dict(persona.overrides)
            # Preserve any pre-existing conflict records deterministically.
            existing_conflicts: list[ValueIR] = []
            prior = overrides.pop("_conflicts", None)
            if isinstance(prior, ListIR):
                existing_conflicts = list(prior.items)
            conflicts: list[ValueIR] = list(existing_conflicts)

            for ref in uses.get("cognition") or []:
                ref_persona = personas.get(ref)
                if ref_persona is None:
                    continue
                for k, v in ref_persona.cognition.items():
                    if k in cognition:
                        # Caller's explicit declaration wins (override
                        # semantics); record only genuine value differences.
                        if cognition[k] != v:
                            # K.5 provenance: conflict records are DERIVED
                            # (deterministic conflict resolution output);
                            # candidate values keep their original tags.
                            conflicts.append(tag_derived(MapIR(entries={
                                "key": StringIR(k),
                                "source_ref": StringIR(ref),
                                "candidates": ListIR(items=[cognition[k], v]),
                                "resolved": cognition[k],
                                "origin": StringIR("uses-merge"),
                            })))
                    else:
                        # K.5 provenance: uses-merged values are DERIVED and
                        # deep-copied so they never alias the ref persona's
                        # authored ValueIR graph (Addendum 6 §2).
                        cognition[k] = tag_derived(v)

            for ref in uses.get("config") or []:
                ref_persona = personas.get(ref)
                if ref_persona is None:
                    continue
                for k, v in ref_persona.config.items():
                    if k in config:
                        if config[k] != v:
                            conflicts.append(tag_derived(MapIR(entries={
                                "key": StringIR(k),
                                "source_ref": StringIR(ref),
                                "candidates": ListIR(items=[config[k], v]),
                                "resolved": config[k],
                                "origin": StringIR("uses-merge"),
                            })))
                    else:
                        config[k] = tag_derived(v)

            if conflicts:
                overrides["_conflicts"] = tag_derived(ListIR(items=conflicts))
            persona.cognition = cognition
            persona.config = config
            persona.overrides = overrides
        finally:
            in_progress.discard(key)
            resolved.add(key)

    def build_cluster_ir(self, ast_cluster: dict[str, Any]) -> ClusterIR:
        """
        Convert an AST cluster declaration into ClusterIR.
        
        Args:
            ast_cluster: Dict-based AST for a cluster declaration
        
        Returns:
            ClusterIR with cognition/config fields populated.
        """
        if not isinstance(ast_cluster, dict):
            raise ValueError(f"Expected cluster AST dict, got {type(ast_cluster)}")

        decl_type = ast_cluster.get("type")
        if decl_type not in {"cluster_cognition", "cluster_config"}:
            raise ValueError(f"Unsupported cluster declaration type: {decl_type}")

        try:
            name_ref = self.get_name_version(ast_cluster.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Cluster declaration missing name/version: {ast_cluster}") from exc
        name = name_ref.name
        version = name_ref.version

        fields = self.build_cluster_fields(ast_cluster.get("body"))
        profile = self._extract_profile(fields)
        profile_refs = self._extract_profile_refs(fields)
        identity = self._extract_map_block(fields, "identity")
        governance = self._extract_map_block(fields, "governance")
        compatibility = self._extract_map_block(fields, "compatibility")
        cognition: dict[str, ValueIR] = {}
        config: dict[str, ValueIR] = {}

        # Preserve cognition/config distinction exactly; no merge in Task 2.
        if decl_type == "cluster_cognition":
            cognition = fields
        else:
            config = fields

        return ClusterIR(
            name=name,
            version=version,
            cognition=cognition,
            config=config,
            profile=profile,
            profile_refs=profile_refs,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
        )

    def build_persona_fields(self, ast_fields: Any) -> dict[str, ValueIR]:
        """
        Convert persona field list AST into dict[str, ValueIR].

        The AST shape is a list of single-key dictionaries emitted by the parser visitor.
        """
        if ast_fields is None:
            return {}

        if not isinstance(ast_fields, list):
            raise ValueError(f"Expected persona field list, got {type(ast_fields)}")
        return self.map_fields(ast_fields)

    def build_cluster_fields(self, ast_fields: Any) -> dict[str, ValueIR]:
        """
        Convert cluster field list AST into dict[str, ValueIR].

        The AST shape is a list of single-key dictionaries emitted by the parser visitor.
        """
        if ast_fields is None:
            return {}

        if not isinstance(ast_fields, list):
            raise ValueError(f"Expected cluster field list, got {type(ast_fields)}")
        return self.map_fields(ast_fields)

    def build_assembly_ir(self, ast_assembly: dict[str, Any]) -> AssemblyIR:
        """
        Convert an AST assembly declaration into AssemblyIR.
        
        Args:
            ast_assembly: Dict-based AST for an assembly declaration
        
        Returns:
            AssemblyIR with graph, nodes, uses, overrides, and metadata.
        """
        if not isinstance(ast_assembly, dict):
            raise ValueError(f"Expected assembly AST dict, got {type(ast_assembly)}")

        if ast_assembly.get("type") != "assembly":
            raise ValueError(f"Unsupported assembly declaration type: {ast_assembly.get('type')}")

        self.log("build_assembly_ir: starting assembly conversion")

        try:
            name_ref = self.get_name_version(ast_assembly.get("name") or {})
        except ValueError as exc:
            raise ValueError(f"Assembly declaration missing name/version: {ast_assembly}") from exc
        name = name_ref.name
        version = name_ref.version

        extends = None
        extends_ref = ast_assembly.get("extends")
        if isinstance(extends_ref, dict) and "name" in extends_ref:
            extends = f"{extends_ref['name']}@{extends_ref.get('version', '')}"
        elif isinstance(extends_ref, str):
            extends = extends_ref

        description: str | None = None
        inputs: dict[str, ValueIR] = {}
        outputs: dict[str, ValueIR] = {}
        uses_ast: Any = None
        graph_ast: Any = None
        nodes_ast: Any = None
        overrides_ast: Any = None
        hooks_ast: Any = None
        signals_ast: Any = None
        memory_ast: Any = None
        metadata_ast: Any = None
        profile: str | None = None
        profile_refs: list[str] = []
        identity: dict[str, ValueIR] = {}
        governance: dict[str, ValueIR] = {}
        compatibility: dict[str, ValueIR] = {}

        body = ast_assembly.get("body") or []
        if not isinstance(body, list):
            body = [body]

        for field in body:
            if not isinstance(field, dict):
                continue
            for key, value in field.items():
                if key == "description":
                    description = value if isinstance(value, str) else str(value)
                elif key == "profile":
                    profile = value if isinstance(value, str) else str(value)
                elif key == "use_profile":
                    if isinstance(value, str):
                        profile_refs.append(value)
                elif key == "identity":
                    if isinstance(value, dict):
                        identity = self.map_fields(value)
                elif key == "governance":
                    if isinstance(value, dict):
                        governance = self.map_fields(value)
                elif key == "compatibility":
                    if isinstance(value, dict):
                        compatibility = self.map_fields(value)
                elif key == "inputs":
                    inputs = self.map_fields(value)
                elif key == "outputs":
                    outputs = self.map_fields(value)
                elif key == "uses":
                    uses_ast = value
                elif key == "graph":
                    graph_ast = value
                elif key == "nodes":
                    nodes_ast = value
                elif key == "overrides":
                    overrides_ast = value
                elif key == "hooks":
                    hooks_ast = value
                elif key == "signals":
                    signals_ast = value
                elif key == "memory":
                    memory_ast = value
                elif key == "metadata":
                    metadata_ast = value

        graph_ir = self.build_graph_ir(graph_ast)
        block_nodes = self._build_nodes_block(nodes_ast)
        merged_nodes = self._merge_assembly_nodes(graph_ir.nodes, block_nodes)
        self.log(
            f"build_assembly_ir: merged nodes graph={len(graph_ir.nodes)} block={len(block_nodes)} total={len(merged_nodes)}"
        )

        # Keep GraphIR node map aligned with assembly-level merged nodes.
        graph_ir = GraphIR(
            nodes=merged_nodes,
            edges=graph_ir.edges,
            directives=graph_ir.directives,
            event_routes=graph_ir.event_routes,
            error_routes=graph_ir.error_routes,
        )

        return AssemblyIR(
            name=name,
            version=version,
            description=description,
            inputs=inputs,
            outputs=outputs,
            uses=self.build_assembly_uses(uses_ast),
            graph=graph_ir,
            nodes=merged_nodes,
            overrides=self.build_assembly_overrides(overrides_ast),
            hooks=self.build_assembly_hooks(hooks_ast),
            signals=self.build_assembly_signals(signals_ast),
            memory=self.build_assembly_memory(memory_ast),
            metadata=self.build_assembly_metadata(metadata_ast),
            profile=profile,
            profile_refs=profile_refs,
            identity=identity,
            governance=governance,
            compatibility=compatibility,
            extends=extends,
        )

    def build_assembly_uses(self, ast_uses: Any) -> list[UseIR]:
        """
        Convert assembly uses AST entries to UseIR list.

        Preserves source declaration order and does not resolve aliases.
        """
        if ast_uses is None:
            return []
        if not isinstance(ast_uses, list):
            return []

        uses: list[UseIR] = []
        for entry in ast_uses:
            if not isinstance(entry, dict):
                continue

            kind = entry.get("type")
            name_info = entry.get("name") or {}
            alias = entry.get("as")

            if kind not in {"persona", "cluster", "assembly"}:
                continue
            if not isinstance(name_info, dict):
                continue

            name = name_info.get("name")
            version = name_info.get("version")
            if not name or not version or not alias:
                continue

            uses.append(UseIR(kind=kind, name=name, version=version, alias=str(alias)))

        return uses

    def build_assembly_overrides(self, ast_overrides: Any) -> list[OverrideIR]:
        """
        Convert assembly overrides AST entries to OverrideIR list.

        Task 2 behavior: parse and preserve only; do not apply overrides.
        """
        if ast_overrides is None:
            return []
        if not isinstance(ast_overrides, list):
            return []

        overrides: list[OverrideIR] = []
        for entry in ast_overrides:
            if not isinstance(entry, dict):
                continue

            target_kind = entry.get("target_kind")
            target_name = entry.get("target_name")
            target_version = entry.get("target_version")
            fields_raw = entry.get("fields")

            # Support common parser-friendly override shapes.
            if not target_name:
                if isinstance(entry.get("name"), dict):
                    target_name = entry["name"].get("name")
                    target_version = entry["name"].get("version")
                elif isinstance(entry.get("name"), str):
                    target_name = entry.get("name")

            if not target_kind and entry.get("kind") in {"persona", "cluster"}:
                target_kind = entry.get("kind")
            if not target_kind and entry.get("type") in {"persona", "cluster"}:
                target_kind = entry.get("type")

            if fields_raw is None:
                if isinstance(entry.get("map"), dict):
                    fields_raw = entry.get("map")
                elif isinstance(entry.get("body"), dict):
                    fields_raw = entry.get("body")

            if not target_name:
                continue

            fields = self.map_fields(fields_raw)
            overrides.append(
                OverrideIR(
                    target_kind=target_kind,
                    target_name=str(target_name),
                    target_version=str(target_version) if target_version is not None else None,
                    fields=fields,
                )
            )

        return overrides

    def build_assembly_memory(self, ast_memory: Any) -> dict[str, ValueIR]:
        """Convert assembly memory map to dict[str, ValueIR]."""
        return self.map_fields(ast_memory)

    def build_assembly_hooks(self, ast_hooks: Any) -> dict[str, HookIR]:
        """Convert assembly hooks map to dict[str, HookIR]."""
        return self.build_node_hooks(ast_hooks)

    def build_assembly_signals(self, ast_signals: Any) -> dict[str, SignalIR]:
        """Convert assembly signals map to dict[str, SignalIR]."""
        return self.build_node_signals(ast_signals)

    def build_assembly_metadata(self, ast_metadata: Any) -> dict[str, ValueIR]:
        """Convert assembly metadata map to dict[str, ValueIR]."""
        return self.map_fields(ast_metadata)

    def build_value_map(self, ast_map: Any) -> dict[str, ValueIR]:
        """Convert a raw AST map/dict to dict[str, ValueIR]."""
        return self.map_fields(ast_map)

    def _build_nodes_block(self, ast_nodes: Any) -> dict[str, NodeIR]:
        """Convert assembly nodes block AST (list of node declarations) to dict[str, NodeIR]."""
        if ast_nodes is None:
            return {}
        if not isinstance(ast_nodes, list):
            return {}

        nodes: dict[str, NodeIR] = {}
        for item in ast_nodes:
            if not isinstance(item, dict) or item.get("type") != "node":
                continue
            node = self.build_node_ir(item)
            if node.id in nodes:
                raise ValueError(f"Duplicate node id in nodes block: {node.id}")
            nodes[node.id] = node
        return nodes

    def _merge_assembly_nodes(
        self,
        graph_nodes: dict[str, NodeIR],
        block_nodes: dict[str, NodeIR],
    ) -> dict[str, NodeIR]:
        """
        Merge graph nodes and nodes block entries.

        Raises ValueError on duplicate IDs across sources.
        """
        merged = dict(graph_nodes)
        for node_id, node in block_nodes.items():
            if node_id in merged:
                raise ValueError(f"Duplicate node id across graph/nodes blocks: {node_id}")
            merged[node_id] = node
        return merged

    # ========================================================================
    # Graph IR Conversion (Ticket 2.4)
    # ========================================================================

    def build_graph_ir(self, ast_graph: list | dict | None) -> GraphIR:
        """
        Convert AST graph block into GraphIR.
        
        The AST graph is a list of items that can include:
        - Edges: {'from': str, 'to': str}
        - Nodes: {'type': 'node', 'id': str, ...}
        - Directives: {directive_name: params_dict}
        
        This method separates all components and builds the GraphIR with:
        - nodes: dict[str, NodeIR] (collected from graph nodes)
        - edges: list[EdgeIR]
        - directives: list[GraphDirectiveIR]
        - event_routes: list[EventRouteIR]
        - error_routes: list[ErrorRouteIR]
        
        Per contract section 6: Do not validate node existence.
        
        Args:
            ast_graph: List of graph items (edges, nodes, directives) or None
        
        Returns:
            GraphIR with all components separated and typed
        """
        if not ast_graph:
            # Empty or None graph
            return GraphIR(
                nodes={},
                edges=[],
                directives=[],
                event_routes=[],
                error_routes=[]
            )
        
        if not isinstance(ast_graph, list):
            # Handle single item wrapped
            ast_graph = [ast_graph]
        
        nodes: dict[str, NodeIR] = {}
        edges: list[EdgeIR] = []
        directives: list[GraphDirectiveIR] = []
        event_routes: list[EventRouteIR] = []
        error_routes: list[ErrorRouteIR] = []
        
        # Process each item in the graph
        for item in ast_graph:
            if not isinstance(item, dict):
                continue
            
            # Check what type of item this is
            if item.get('type') == 'node':
                # It's a node declaration
                node_ir = self.build_node_ir(item)
                nodes[node_ir.id] = node_ir
            
            elif 'from' in item and 'to' in item:
                # It's an edge
                edge_ir = self.build_edge_ir(item)
                if edge_ir:
                    edges.append(edge_ir)
            
            else:
                # It's a directive (a dict with directive name as key)
                for directive_name, params in item.items():
                    # Type the directive based on name
                    if directive_name.startswith('on event'):
                        # EventRouteIR
                        event_route = self.build_event_route_ir(directive_name, params)
                        if event_route:
                            event_routes.append(event_route)
                    elif directive_name == 'on_error' or directive_name.startswith('on_error'):
                        # ErrorRouteIR
                        error_route = self.build_error_route_ir(directive_name, params)
                        if error_route:
                            error_routes.append(error_route)
                    else:
                        # GraphDirectiveIR
                        directive_ir = self.build_graph_directive_ir(directive_name, params)
                        if directive_ir:
                            directives.append(directive_ir)
        
        return GraphIR(
            nodes=nodes,
            edges=edges,
            directives=directives,
            event_routes=event_routes,
            error_routes=error_routes
        )

    def build_edge_ir(self, ast_edge: dict[str, Any]) -> EdgeIR | None:
        """
        Convert AST edge into EdgeIR.
        
        AST edge structure: {'from': str, 'to': str}
        
        Per contract section 8: Graph edges referencing unknown nodes are allowed (validation Task 3).
        
        Args:
            ast_edge: Edge dict with 'from' and 'to' keys
        
        Returns:
            EdgeIR or None if invalid
        """
        if not isinstance(ast_edge, dict):
            return None
        
        source = ast_edge.get('from')
        target = ast_edge.get('to')
        
        if not source or not target:
            self.log(f"Warning: Incomplete edge: {ast_edge}")
            return None
        
        return EdgeIR(source=str(source), target=str(target))

    def build_graph_directive_ir(self, directive_name: str, params: Any) -> GraphDirectiveIR | None:
        """
        Convert AST directive into GraphDirectiveIR.
        
        EBNF form: Identifier [Reference] Map
        
        The directive_name may include an optional reference in the form "name reference".
        Example: "cache redis" has name="cache" and reference="redis"
        
        Args:
            directive_name: The directive name (possibly with reference like "cache redis")
            params: The params dict from the directive
        
        Returns:
            GraphDirectiveIR or None if invalid
        """
        if not directive_name:
            return None
        
        # Parse directive name to extract optional reference
        # Format: "name" or "name reference"
        parts = directive_name.strip().split(' ', 1)
        name = parts[0]
        reference_str = parts[1] if len(parts) > 1 else None
        
        # Convert reference if present
        ref_ir = self._parse_reference(reference_str) if reference_str else None
        
        # Convert params
        if isinstance(params, dict):
            params_ir = {k: self.convert_value(v) for k, v in params.items()}
        else:
            params_ir = {}
        
        return GraphDirectiveIR(name=name, reference=ref_ir, params=params_ir)

    def build_event_route_ir(self, directive_name: str, params: Any) -> EventRouteIR | None:
        """
        Convert AST event directive into EventRouteIR.
        
        EBNF: Directives named `on event.*` map to EventRouteIR
        
        The directive_name is expected to be "on event.xxx"
        The params should contain routing information (target node).
        
        Args:
            directive_name: The directive name like "on event.ready"
            params: The event route params (dict)
        
        Returns:
            EventRouteIR or None if invalid
        """
        if not directive_name or not directive_name.startswith('on event'):
            return None
        
        # Extract event name from "on event.xxx"
        # Common forms: "on event.ready", "on event.error", etc.
        if '.' in directive_name:
            event_name = directive_name.split('.', 1)[1]
        else:
            event_name = directive_name
        
        # Extract source/target from params
        source = "any"
        target = None
        if isinstance(params, dict):
            source = (
                params.get('source')
                or params.get('from')
                or params.get('node')
                or params.get('emitter')
                or 'any'
            )
            source = str(source)

            # Look for target in params (could be 'target', 'node', etc.)
            target = params.get('target') or params.get('node') or params.get('to')
            if target:
                target = str(target)
        
        if not target:
            self.log(f"Warning: Event route without target: {directive_name}")
            return None
        
        return EventRouteIR(source=source, event=event_name, target=target)

    def build_error_route_ir(self, directive_name: str, params: Any) -> ErrorRouteIR | None:
        """
        Convert AST error route directive into ErrorRouteIR.
        
        EBNF: Directives named `on_error` map to ErrorRouteIR
        
        Args:
            directive_name: The directive name like "on_error"
            params: The error route params (dict with source/target or similar)
        
        Returns:
            ErrorRouteIR or None if invalid
        """
        if not directive_name or not (directive_name == 'on_error' or directive_name.startswith('on_error')):
            return None
        
        # Extract source and target from params
        source = None
        target = None
        
        if isinstance(params, dict):
            # Common patterns: source/target, from/to, node/handler
            source = params.get('source') or params.get('from') or params.get('node')
            target = params.get('target') or params.get('to') or params.get('handler')
            
            if source:
                source = str(source)
            if target:
                target = str(target)
        
        if not source or not target:
            self.log(f"Warning: Error route without source/target: {directive_name}")
            return None
        
        return ErrorRouteIR(source=source, target=target)

    # ========================================================================
    # Node IR Conversion (Ticket 2.3)
    # ========================================================================

    def build_node_ir(self, ast_node: dict[str, Any]) -> NodeIR:
        """
        Convert AST node declaration into NodeIR.
        
        Processes all known blocks (args, routing, providers, models, execution, memory, hooks, signals)
        and collects unknown blocks into generic_blocks.
        
        Args:
            ast_node: Dict-based AST node with structure:
                {
                    'type': 'node',
                    'id': str,
                    'uses': str | dict,
                    'body': [list of field dicts]
                }
        
        Returns:
            NodeIR with all block fields populated
        """
        if not isinstance(ast_node, dict) or ast_node.get('type') != 'node':
            raise ValueError(f"Expected node AST, got {ast_node}")
        
        node_id = ast_node.get('id')
        if not node_id:
            raise ValueError("Node must have an 'id'")
        
        # Extract 'using' field (can be string alias or NameWithVersion dict)
        # Do NOT resolve — just preserve as-is
        uses_raw = ast_node.get('uses')
        using = self._normalize_using(uses_raw)
        
        # Process body fields
        body = ast_node.get('body', [])
        if not isinstance(body, list):
            body = [body] if body else []
        
        # Initialize all block fields
        args: dict[str, ValueIR] = {}
        routing: dict[str, ValueIR] = {}
        providers: dict[str, ValueIR] = {}
        models: dict[str, ValueIR] = {}
        execution: dict[str, ValueIR] = {}
        memory: dict[str, ValueIR] = {}
        generic_blocks: dict[str, dict[str, ValueIR]] = {}
        hooks: dict[str, HookIR] = {}
        signals: dict[str, SignalIR] = {}
        
        # Process each field in body
        for field_dict in body:
            if not isinstance(field_dict, dict):
                continue
            
            for field_name, field_value in field_dict.items():
                if field_name == 'args':
                    args = self.build_node_args(field_value)
                elif field_name == 'routing':
                    routing = self.build_node_routing(field_value)
                elif field_name == 'providers':
                    providers = self.build_node_providers(field_value)
                elif field_name == 'models':
                    models = self.build_node_models(field_value)
                elif field_name == 'execution':
                    execution = self.build_node_execution(field_value)
                elif field_name == 'memory':
                    memory = self.build_node_memory(field_value)
                elif field_name == 'hooks':
                    hooks = self.build_node_hooks(field_value)
                elif field_name == 'signals':
                    signals = self.build_node_signals(field_value)
                else:
                    # Unknown block → generic_blocks
                    generic = self.build_node_generic_blocks(field_value)
                    if generic:
                        generic_blocks[field_name] = generic
        
        return NodeIR(
            id=node_id,
            using=using,
            args=args,
            routing=routing,
            providers=providers,
            models=models,
            execution=execution,
            memory=memory,
            generic_blocks=generic_blocks,
            hooks=hooks,
            signals=signals
        )

    def build_node_args(self, ast_args: Any) -> dict[str, ValueIR]:
        """
        Convert AST args block to dict[str, ValueIR].
        
        Args:
            ast_args: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_args is None:
            return {}
        return self.map_fields(ast_args)

    def build_node_routing(self, ast_routing: Any) -> dict[str, ValueIR]:
        """
        Convert AST routing block to dict[str, ValueIR].
        
        Args:
            ast_routing: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_routing is None:
            return {}
        return self.map_fields(ast_routing)

    def build_node_providers(self, ast_providers: Any) -> dict[str, ValueIR]:
        """
        Convert AST providers block to dict[str, ValueIR].
        
        Args:
            ast_providers: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_providers is None:
            return {}
        return self.map_fields(ast_providers)

    def build_node_models(self, ast_models: Any) -> dict[str, ValueIR]:
        """
        Convert AST models block to dict[str, ValueIR].
        
        Args:
            ast_models: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_models is None:
            return {}
        return self.map_fields(ast_models)

    def build_node_execution(self, ast_exec: Any) -> dict[str, ValueIR]:
        """
        Convert AST execution block to dict[str, ValueIR].
        
        Args:
            ast_exec: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_exec is None:
            return {}
        return self.map_fields(ast_exec)

    def build_node_memory(self, ast_mem: Any) -> dict[str, ValueIR]:
        """
        Convert AST memory block to dict[str, ValueIR].
        
        Args:
            ast_mem: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_mem is None:
            return {}
        return self.map_fields(ast_mem)

    def build_node_generic_blocks(self, ast_block: Any) -> dict[str, ValueIR]:
        """
        Convert an unknown generic block to dict[str, ValueIR].
        
        Args:
            ast_block: Map value from AST (dict)
        
        Returns:
            Dict with converted values
        """
        if ast_block is None:
            return {}
        return self.map_fields(ast_block)

    def build_node_hooks(self, ast_hooks: Any) -> dict[str, HookIR]:
        """
        Convert AST hooks block to dict[str, HookIR].
        
        Hooks are maps where each key is a hook name and value is the hook body (another map).
        
        Args:
            ast_hooks: Map value from AST (dict of dicts)
        
        Returns:
            Dict mapping hook names to HookIR
        """
        if ast_hooks is None:
            return {}
        
        if not isinstance(ast_hooks, dict):
            return {}
        
        hooks = {}
        for hook_name, hook_body in ast_hooks.items():
            # hook_body should be a dict (the hook's configuration)
            if isinstance(hook_body, dict):
                body_ir = {k: self.convert_value(v) for k, v in hook_body.items()}
            else:
                body_ir = {}
            
            hooks[hook_name] = HookIR(name=hook_name, body=body_ir)
        
        return hooks

    def build_node_signals(self, ast_signals: Any) -> dict[str, SignalIR]:
        """
        Convert AST signals block to dict[str, SignalIR].
        
        Signals are maps where each key is signal name and value is the description.
        
        Args:
            ast_signals: Map value from AST (dict)
        
        Returns:
            Dict mapping signal names to SignalIR
        """
        if ast_signals is None:
            return {}
        
        if not isinstance(ast_signals, dict):
            return {}
        
        signals = {}
        for signal_name, description in ast_signals.items():
            # description can be a string or ValueIR
            if isinstance(description, str):
                desc_str = description
            else:
                desc_str = str(description)
            
            signals[signal_name] = SignalIR(name=signal_name, description=desc_str)
        
        return signals

    # ========================================================================
    # ValueIR Conversion (Ticket 2.2)
    # ========================================================================

    def convert_value(self, ast_value: Any) -> ValueIR:
        """
        Convert a raw AST value to a canonical ValueIR type.
        
        Dispatches to appropriate converter based on value type:
        - None → NullIR
        - bool → BooleanIR
        - int/float → NumberIR
        - str → StringIR or InterpolatedStringIR (if contains interpolations) or ReferenceIR (if starts with $)
        - list → ListIR
        - dict → MapIR or HeredocIR (if has heredoc structure)
        
        Args:
            ast_value: Raw AST value (any Python type)
        
        Returns:
            Corresponding ValueIR subclass
        """
        if ast_value is None:
            return self.convert_null(ast_value)

        if isinstance(ast_value, bool):
            return self.convert_boolean(ast_value)

        if isinstance(ast_value, (int, float)):
            return self.convert_number(ast_value)

        if isinstance(ast_value, str):
            # Detect heredoc (should be rare in AST since visitor converts)
            # But check for interpolations or references
            if self._is_interpolated_string(ast_value):
                return self.convert_string(ast_value)
            elif self._is_reference(ast_value):
                return self.convert_reference(ast_value)
            else:
                return self.convert_string(ast_value)

        if isinstance(ast_value, list):
            return ListIR(items=self.list_values(ast_value))

        if isinstance(ast_value, dict):
            # Could be a map or a heredoc representation
            if self._is_heredoc_dict(ast_value):
                return self.convert_heredoc(ast_value)
            else:
                return self.convert_map(ast_value)

        # Fallback for unknown types
        raise ValueError(f"Unknown AST value type: {type(ast_value)} = {ast_value}")

    def convert_string(self, ast_string: Any) -> StringIR | InterpolatedStringIR:
        """
        Convert AST string value into StringIR or InterpolatedStringIR.
        
        Detects and extracts interpolations in the form:
        - ${reference}
        - ${reference:format}
        - {{reference}}
        
        Args:
            ast_string: String value from AST
        
        Returns:
            StringIR if no interpolations, InterpolatedStringIR if interpolations present
        """
        if not isinstance(ast_string, str):
            # If it's a dict, it might be heredoc structure
            if isinstance(ast_string, dict) and self._is_heredoc_dict(ast_string):
                return self.convert_heredoc(ast_string)
            return StringIR(value=str(ast_string))

        # Extract interpolations
        parts = []
        last_end = 0
        
        # Match both ${...} and {{...}} patterns
        # Pattern: ${ reference [:format] } or {{ reference }}
        pattern = r'\$\{([^}]*?)\}|\{\{([^}]*?)\}\}'
        
        for match in re.finditer(pattern, ast_string):
            # Add literal text before this interpolation
            if match.start() > last_end:
                literal = ast_string[last_end:match.start()]
                if parts and isinstance(parts[-1], str):
                    parts[-1] += literal
                else:
                    parts.append(literal)
            
            # Extract reference and format
            interp_content = match.group(1) if match.group(1) is not None else match.group(2)
            interp_content = interp_content.strip()
            
            ref_str, format_spec, filters = self._parse_interpolation_content(interp_content)

            # Colon format shorthand (${ref:format}) is legacy; emit a
            # deterministic deprecation diagnostic each time it is used.
            if format_spec is not None:
                self._emit_interpolation_deprecation(ref_str, format_spec)

            # Create ReferenceIR from reference string
            ref_ir = self._parse_reference(ref_str)
            interp_ir = InterpolationIR(reference=ref_ir, format=format_spec, filters=filters)
            parts.append(interp_ir)
            
            last_end = match.end()
        
        # Add remaining literal text
        if last_end < len(ast_string):
            literal = ast_string[last_end:]
            if parts and isinstance(parts[-1], str):
                parts[-1] += literal
            else:
                parts.append(literal)
        
        # Return appropriate type
        if not parts:
            return StringIR(value=ast_string)
        
        if any(isinstance(p, InterpolationIR) for p in parts):
            return InterpolatedStringIR(parts=parts)
        
        return StringIR(value=''.join(str(p) for p in parts))

    def _emit_interpolation_deprecation(self, ref_str: str, format_spec: str) -> None:
        """
        Emit a deterministic deprecation warning for legacy colon format
        shorthand (``${ref:format}``), following the Addendum 7 §6
        IR-level deprecation diagnostics pattern.

        Canonical interpolation syntax is plain ``{{ref}}`` for reference
        resolution, or pipe filter chains (``${ref | filter(args)}``); see
        docs/design/chord/interpolation.md.
        """
        legacy = "${" + ref_str + ":" + format_spec + "}"
        message = (
            legacy
            + " uses deprecated colon format shorthand; "
            + "use pipe filter syntax ${"
            + ref_str
            + " | filter(args)} or plain {{ref}} instead"
        )
        self.diagnostics.append({
            "code": "DEP-INTERP-001",
            "severity": "warning",
            "category": "interpolation",
            "message": message,
        })
        # UserWarning (not DeprecationWarning) so the warning is visible
        # under Python's default filters during normal compilation runs.
        warnings.warn(message, UserWarning, stacklevel=3)

    def _parse_interpolation_content(
        self,
        content: str,
    ) -> tuple[str, str | None, list[FilterCallIR]]:
        segments = self._split_top_level(content, "|")
        base_segment = segments[0].strip() if segments else ""

        # Pipe syntax takes precedence when '|' is present.
        if len(segments) > 1:
            filters: list[FilterCallIR] = []
            for segment in segments[1:]:
                filter_expr = segment.strip()
                if not filter_expr:
                    continue
                filters.append(self._parse_filter_call_ir(filter_expr))
            return base_segment, None, filters

        if ":" in base_segment:
            ref_str, format_spec = base_segment.split(":", 1)
            return ref_str.strip(), format_spec.strip(), []

        return base_segment, None, []

    def _parse_filter_call_ir(self, filter_expr: str) -> FilterCallIR:
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(?:\((.*)\))?$", filter_expr)
        if match is None:
            return FilterCallIR(name=filter_expr, args=[])

        name = match.group(1)
        raw_args = match.group(2)
        if raw_args is None or not raw_args.strip():
            return FilterCallIR(name=name, args=[])

        args = [self._parse_filter_argument_ir(arg.strip()) for arg in self._split_top_level(raw_args, ",") if arg.strip()]
        return FilterCallIR(name=name, args=args)

    # Backward-compatible alias.
    def _parse_pipe_call_ir(self, pipe_expr: str) -> FilterCallIR:
        return self._parse_filter_call_ir(pipe_expr)

    def _parse_filter_argument_ir(self, arg: str) -> ValueIR:
        if len(arg) >= 2 and arg[0] == arg[-1] and arg[0] in ('"', "'"):
            try:
                value = ast.literal_eval(arg)
            except (ValueError, SyntaxError):
                return StringIR(value=arg[1:-1])
            if isinstance(value, str):
                return StringIR(value=value)
            return StringIR(value=arg[1:-1])

        lowered = arg.lower()
        if lowered == "true":
            return BooleanIR(value=True)
        if lowered == "false":
            return BooleanIR(value=False)
        if lowered == "null":
            return NullIR()

        try:
            if "." in arg:
                return NumberIR(value=float(arg))
            return NumberIR(value=int(arg))
        except ValueError:
            # Keep backward-compatible behavior for bare words.
            return StringIR(value=arg)

    def _split_top_level(self, text: str, delimiter: str) -> list[str]:
        chunks: list[str] = []
        current: list[str] = []
        depth = 0
        quote: str | None = None
        escape_next = False

        for char in text:
            if escape_next:
                current.append(char)
                escape_next = False
                continue

            if quote is not None:
                if char == "\\":
                    current.append(char)
                    escape_next = True
                    continue
                if char == quote:
                    quote = None
                current.append(char)
                continue

            if char in ('"', "'"):
                quote = char
                current.append(char)
                continue

            if char == "(":
                depth += 1
                current.append(char)
                continue

            if char == ")":
                depth = max(0, depth - 1)
                current.append(char)
                continue

            if char == delimiter and depth == 0:
                chunks.append("".join(current))
                current = []
                continue

            current.append(char)

        chunks.append("".join(current))
        return chunks

    def convert_number(self, ast_number: int | float) -> NumberIR:
        """
        Convert AST number to NumberIR.
        
        Args:
            ast_number: int or float from AST
        
        Returns:
            NumberIR wrapping the number
        """
        if not isinstance(ast_number, (int, float)):
            try:
                if '.' in str(ast_number) or 'e' in str(ast_number).lower():
                    ast_number = float(ast_number)
                else:
                    ast_number = int(ast_number)
            except (ValueError, TypeError):
                raise ValueError(f"Cannot convert {ast_number} to number")
        
        return NumberIR(value=ast_number)

    def convert_boolean(self, ast_bool: bool) -> BooleanIR:
        """
        Convert AST boolean to BooleanIR.
        
        Args:
            ast_bool: bool from AST
        
        Returns:
            BooleanIR wrapping the boolean
        """
        if isinstance(ast_bool, str):
            ast_bool = ast_bool.lower() == 'true'
        return BooleanIR(value=bool(ast_bool))

    def convert_null(self, ast_null: None) -> NullIR:
        """
        Convert AST null to NullIR.
        
        Args:
            ast_null: None from AST
        
        Returns:
            NullIR (no fields)
        """
        return NullIR()

    def convert_list(self, ast_list: list) -> ListIR:
        """
        Convert AST list to ListIR.
        
        Recursively converts all items via convert_value.
        
        Args:
            ast_list: list from AST
        
        Returns:
            ListIR with converted items
        """
        if not isinstance(ast_list, list):
            raise ValueError(f"Expected list, got {type(ast_list)}")
        
        items = [self.convert_value(item) for item in ast_list]
        return ListIR(items=items)

    def convert_map(self, ast_map: dict) -> MapIR:
        """
        Convert AST map to MapIR.
        
        Normalizes all MapEntry syntactic forms into canonical dict[str, ValueIR]:
        - key value → {"key": ValueIR}
        - key: value → {"key": ValueIR}
        - a.b.c: value → {"a.b.c": ValueIR}
        - key -> target → {"key": StringIR("target")}
        - key id -> target → handled in normalization
        
        Args:
            ast_map: dict from AST (keys are already normalized by ASTBuilder)
        
        Returns:
            MapIR with entries converted
        """
        if not isinstance(ast_map, dict):
            raise ValueError(f"Expected dict, got {type(ast_map)}")
        
        entries = {}
        for key, value in ast_map.items():
            # Normalize arrow forms: "key -> target" becomes StringIR("target")
            if isinstance(value, str) and value.startswith('-> '):
                # Arrow form: convert target to StringIR
                target = value[3:].strip()
                entries[key] = StringIR(value=target)
            elif isinstance(value, str) and ' -> ' in value:
                # Complex form: "left -> right"
                parts = value.split(' -> ')
                # Keep as is for now, will be handled distinctly in Task 2.3
                entries[key] = StringIR(value=value)
            else:
                # Regular value, convert normally
                entries[key] = self.convert_value(value)
        
        return MapIR(entries=entries)

    def convert_reference(self, ast_ref: str) -> ReferenceIR:
        """
        Convert AST reference string to ReferenceIR.
        
        Expects a dotted path like "foo.bar.baz".
        
        Args:
            ast_ref: Reference string from AST (dotted path)
        
        Returns:
            ReferenceIR with path list
        """
        return self._parse_reference(ast_ref)

    def convert_heredoc(self, ast_heredoc: dict | str) -> HeredocIR:
        """
        Convert AST heredoc into HeredocIR.
        
        Preserves all heredoc structure:
        - tag: optional identifier
        - raw: RAW prefix flag
        - terminator: the end marker
        - content: the body text (preserved exactly)
        - interpolations: list of extracted ReferenceIRs if not raw
        
        Args:
            ast_heredoc: Heredoc from AST (currently just string, may be enhanced)
        
        Returns:
            HeredocIR with all structure preserved
        """
        # Current AST visitor returns heredoc as string, so we need to parse it
        # The heredoc syntax is: << [TAG] [RAW:] TERMINATOR \n body \n TERMINATOR
        
        if isinstance(ast_heredoc, str):
            # Parse the heredoc string
            # This is a simplified handler; full parsing would extract tag, raw, terminator
            # For now, treat entire content as plain heredoc
            return HeredocIR(
                tag=None,
                raw=False,
                terminator="EOF",
                content=ast_heredoc,
                interpolations=None
            )
        
        if isinstance(ast_heredoc, dict):
            # If AST visitor enhanced to pass structured dict
            tag = ast_heredoc.get('tag')
            raw = ast_heredoc.get('raw', False)
            terminator = ast_heredoc.get('terminator', 'EOF')
            content = ast_heredoc.get('content', '')

            # Prefer parser-emitted interpolation nodes when available.
            interpolations: list[ReferenceIR] | None = None
            if not raw:
                provided = ast_heredoc.get('interpolations')
                if isinstance(provided, list):
                    parsed: list[ReferenceIR] = []
                    for item in provided:
                        if isinstance(item, str):
                            parsed.append(self._parse_reference(item))
                        elif isinstance(item, dict):
                            if isinstance(item.get('path'), list):
                                parsed.append(ReferenceIR(path=[str(p) for p in item['path']]))
                            elif isinstance(item.get('reference'), str):
                                parsed.append(self._parse_reference(item['reference']))
                    interpolations = parsed if parsed else None
                else:
                    interpolations = self._extract_heredoc_interpolations(content)
            
            return HeredocIR(
                tag=tag,
                raw=raw,
                terminator=terminator,
                content=content,
                interpolations=interpolations
            )
        
        raise ValueError(f"Cannot convert heredoc of type {type(ast_heredoc)}")


# ============================================================================
# Private Helper Methods
# ============================================================================

    def _is_interpolated_string(self, value: str) -> bool:
        """Check if a string contains interpolation syntax."""
        return bool(re.search(r'\$\{[^}]*\}|\{\{[^}]*\}\}', value))

    def _is_reference(self, value: str) -> bool:
        """Check if a value looks like a reference (dotted path without special chars)."""
        # References are just dotted identifiers, no special syntax
        # They're typically returned by visitReferenceValue in AST
        # For now, treat as string unless it's clearly meant as reference
        return False  # Let it be treated as string for now

    def _is_heredoc_dict(self, value: dict) -> bool:
        """Check if a dict represents heredoc structure."""
        return 'tag' in value or 'raw' in value or 'terminator' in value or 'content' in value

    def _parse_reference(self, ref_str: str) -> ReferenceIR:
        """
        Parse a reference string into ReferenceIR.
        
        Handles dotted paths like "foo.bar.baz" → ["foo", "bar", "baz"].
        """
        if not isinstance(ref_str, str):
            ref_str = str(ref_str)
        
        parts = [p.strip() for p in ref_str.split('.') if p.strip()]
        if not parts:
            parts = ['']
        
        return ReferenceIR(path=parts)

    def _normalize_using(self, uses_raw: Any) -> str | NameVersionRef:
        """
        Normalize the 'using' field from AST.
        
        Can be:
        - A string (alias)
        - A dict with name/version keys (NameWithVersion)
        - A NameVersionRef (if already parsed)
        
        Returns as-is without resolution per contract section 6.
        """
        if uses_raw is None:
            return ""
        
        if isinstance(uses_raw, str):
            return uses_raw
        
        if isinstance(uses_raw, dict):
            name = uses_raw.get('name', '')
            version = uses_raw.get('version', '')
            if name and version:
                return NameVersionRef(name=name, version=version)
            return f"{name}@{version}" if (name or version) else ""
        
        if isinstance(uses_raw, NameVersionRef):
            return uses_raw
        
        return str(uses_raw)

    def _extract_heredoc_interpolations(self, content: str) -> list[ReferenceIR] | None:
        """
        Extract interpolation references from heredoc content.
        
        Returns list of ReferenceIR if any interpolations found, else None.
        """
        interpolations = []
        pattern = r'\$\{([^}]*?)\}|\{\{([^}]*?)\}\}'
        
        for match in re.finditer(pattern, content):
            interp_content = match.group(1) if match.group(1) is not None else match.group(2)
            interp_content = interp_content.strip()
            
            # Remove format spec if present
            if ':' in interp_content:
                ref_str = interp_content.split(':', 1)[0].strip()
            else:
                ref_str = interp_content
            
            interpolations.append(self._parse_reference(ref_str))

        return interpolations if interpolations else None


# ==========================================================================
# ==========================================================================
# WS6-D D2-L3 (COMMISSION-02 §8, IMP-04/LANG-D11): immutable lexical binding
# construction. Module-level helpers so the IRBuilder, the IRValidator and
# any future lowering surface share one closed operand-shape contract.
#
# Static guarantees established at lowering (the main pipeline path):
#   - every binding value is a closed typed operand dict (literal /
#     reference / expression) with typed, finite literals;
#   - binding names are unique within the stage scope, never shadow a WS-3
#     reference root and never use the reserved runtime ``__`` prefix
#     (namespace separation, COMMISSION-02 §5.4);
#   - every reference operand resolves to either an earlier binding in the
#     same scope or a WS-3 root path. Forward references and unknown
#     references are rejected explicitly; because evaluation is in source
#     order, every lexical cycle necessarily contains a forward reference
#     and is therefore rejected by the same guard (matrix F-L3-38).
#
# Evaluation semantics live in chorais/runtime/expression_evaluator.py and
# reuse the accepted D2-L2 numeric oracle; resolution flows through the
# single WS-3 resolver chain — no second resolver (COMMISSION-02 §5.1).
# ==========================================================================

# Mirror of the WS3-A ratified five-root reference vocabulary (AD-1) as
# declared in chorais/runtime/stage_executor.py::WS3A_BINDING_ROOTS. The
# runtime constant is authoritative; this mirror exists because chord.ir must
# not import chorais.runtime (the runtime imports chord IR, and
# stage_executor imports effective_builder lazily precisely to avoid the
# import cycle). Divergence is caught by the reconciliation assertion in
# tests/unit/test_ws6d_d2l3_expressions.py.
# WS-LE LE-M2: ``definitions`` joins the mirrored root vocabulary as the
# read-only consumption root for the execution-scoped immutable define
# publication namespace (runtime WS3A_BINDING_ROOTS remains authoritative;
# the reconciliation assertion in test_ws6d_d2l3_expressions.py keeps the
# mirror aligned).
WS3_BINDING_ROOT_NAMES = frozenset({"inputs", "stages", "joins", "memory", "error", "definitions"})

_BINDING_LITERAL_VALUE_TYPES = frozenset({"integer", "number", "string", "boolean", "null"})
_BINDING_REFERENCE_SEGMENT_KINDS = frozenset({"field", "index", "computed_index"})


def _validate_binding_operand_dict(operand: Any, *, binding_name: str, stage_name: str) -> None:
    """Recursively validate a typed binding operand dict against the closed
    D2 operand shapes (literal/reference/expression).

    Raises ValueError with a binding-scoped message on any shape violation,
    including non-finite numeric literals (IMP-09/LANG-AP40).
    """
    if not isinstance(operand, dict):
        raise ValueError(
            f"Lexical binding '{binding_name}' in stage '{stage_name}' "
            f"contains a non-dict operand ({type(operand).__name__})"
        )
    operand_type = operand.get("type")
    if operand_type == "literal":
        value_type = operand.get("value_type")
        if value_type not in _BINDING_LITERAL_VALUE_TYPES:
            raise ValueError(
                f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                f"has unsupported literal value_type: {value_type!r}"
            )
        value = operand.get("value")
        if value_type == "null":
            if "value" not in operand or value is not None:
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a null literal with a non-null value"
                )
        elif value_type == "boolean":
            if not isinstance(value, bool):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a boolean literal whose value is not a bool"
                )
        elif value_type == "integer":
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has an integer literal whose value is not an integer"
                )
        elif value_type == "number":
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a numeric literal whose value is not a number"
                )
            if not math.isfinite(float(value)):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "carries a non-finite numeric literal: Chord rejects NaN, "
                    "infinity and out-of-range numeric values (IMP-09, F-L3-26/27)"
                )
        elif value_type == "string":
            if not isinstance(value, str):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a string literal whose value is not a string"
                )
        return
    if operand_type == "reference":
        path = operand.get("path")
        if (
            not isinstance(path, list)
            or not path
            or not all(isinstance(segment, str) and segment.strip() for segment in path)
        ):
            raise ValueError(
                f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                "has a reference operand whose path is not a non-empty list "
                "of non-empty string segments"
            )
        kinds = operand.get("segment_kinds")
        if kinds is not None:
            if (
                not isinstance(kinds, list)
                or len(kinds) != len(path)
                or not all(kind in _BINDING_REFERENCE_SEGMENT_KINDS for kind in kinds)
            ):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a reference operand whose segment_kinds do not match "
                    "its path segments"
                )
        # WS-LE LE-M1: computed-index operand carriage. Present only on
        # operands carrying computed segments; aligned 1:1 with the path so
        # each computed segment has exactly one typed operand dict.
        index_operands = operand.get("index_operands")
        if index_operands is not None:
            if (
                not isinstance(index_operands, list)
                or len(index_operands) != len(path)
            ):
                raise ValueError(
                    f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                    "has a reference operand whose index_operands do not match "
                    "its path segments"
                )
            for index_operand in index_operands:
                if index_operand is None:
                    continue
                _validate_binding_operand_dict(
                    index_operand, binding_name=binding_name, stage_name=stage_name
                )
        return
    if operand_type == "expression":
        op = operand.get("op")
        if op not in EXPRESSION_OPS:
            raise ValueError(
                f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                f"uses unsupported expression operator: {op!r}"
            )
        operands = operand.get("operands")
        if not isinstance(operands, list) or not operands:
            raise ValueError(
                f"Lexical binding '{binding_name}' in stage '{stage_name}' "
                "has an expression operand with an empty operand list"
            )
        for child in operands:
            _validate_binding_operand_dict(child, binding_name=binding_name, stage_name=stage_name)
        return
    raise ValueError(
        f"Lexical binding '{binding_name}' in stage '{stage_name}' has "
        f"unsupported operand type: {operand_type!r}"
    )


def _iter_reference_operands(operand: Any) -> Any:
    """Yield ``(path, segment_kinds)`` for every reference operand in a typed
    operand dict, in deterministic depth-first order."""
    if not isinstance(operand, dict):
        return
    operand_type = operand.get("type")
    if operand_type == "reference":
        path = operand.get("path")
        if isinstance(path, list) and path:
            kinds = operand.get("segment_kinds")
            yield path, list(kinds) if isinstance(kinds, list) else []
        # WS-LE LE-M1: computed-index operands are themselves reference or
        # expression operands (e.g. ``items[idx]`` where ``idx`` is itself a
        # reference); walk them so lexical classification and undeclared-name
        # fail-closed behaviour apply inside index positions too.
        index_operands = operand.get("index_operands")
        if isinstance(index_operands, list):
            for index_operand in index_operands:
                yield from _iter_reference_operands(index_operand)
        return
    if operand_type == "expression":
        for child in operand.get("operands") or []:
            yield from _iter_reference_operands(child)


def _build_stage_binding_decls(binding_decls: Any, *, stage_name: str) -> list[BindingDeclIR]:
    """Construct a stage's immutable lexical binding scope, fail-closed.

    See the module-level D2-L3 section for the static contract. Returns the
    bindings in deterministic ``(source_order, name)`` order; empty input
    yields an empty list so binding-free stages keep their exact prior shape.
    """
    if binding_decls is None:
        return []
    if not isinstance(binding_decls, list):
        raise ValueError(
            f"Stage '{stage_name}' binding_decls must be a list of binding "
            f"declarations, got {type(binding_decls).__name__}"
        )

    # Pass 1: names — reserved-root collision, reserved prefix, duplicates.
    all_names: dict[str, int] = {}
    for raw in binding_decls:
        if not isinstance(raw, dict) or raw.get("type") != "binding_decl":
            declared_type = (
                repr(raw.get("type"))
                if isinstance(raw, dict)
                else type(raw).__name__
            )
            raise ValueError(
                f"Stage '{stage_name}' carries a malformed binding declaration "
                f"(expected type 'binding_decl', got {declared_type})"
            )
        name = raw.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(
                f"Stage '{stage_name}' carries a lexical binding with an "
                "empty name"
            )
        name = name.strip()
        # WS-LE LE-M2: additive kind carriage ('let' | 'define'); absence
        # keeps the historical let shape. Unknown kinds fail closed so a
        # future construct cannot silently degrade to a publication or a
        # lexical binding.
        decl_kind = raw.get("kind", "let")
        if decl_kind not in ("let", "define"):
            raise ValueError(
                f"Stage '{stage_name}' binding '{name}' carries unsupported "
                f"binding kind {decl_kind!r}; the admitted kinds are "
                "'let' (WS6-D D2-L3) and 'define' (WS-LE LE-M2)"
            )
        if name in WS3_BINDING_ROOT_NAMES:
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' collides "
                "with a reserved WS-3 reference root (namespace separation, "
                "COMMISSION-02 §5.4); lexical names must not shadow: "
                + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
            )
        if name.startswith("__"):
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' uses the "
                "reserved runtime '__' name prefix; reserved runtime channels "
                "are not author-addressable"
            )
        if name in all_names:
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' is declared "
                "more than once in the same lexical scope; bindings are "
                "immutable and unique per scope (COMMISSION-02 §5.3, F-L3-30)"
            )
        raw_order = raw.get("source_order")
        if isinstance(raw_order, bool) or not isinstance(raw_order, int) or raw_order < 0:
            raw_order = len(all_names)
        all_names[name] = raw_order

    # Pass 2: values and reference classification under source-order
    # evaluation semantics. ``declared`` holds bindings visible to the
    # current declaration (strictly earlier in the scope).
    declared: dict[str, int] = {}
    result: list[BindingDeclIR] = []
    for raw in binding_decls:
        name = str(raw["name"]).strip()
        value = raw.get("value")
        if not isinstance(value, dict):
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' must carry "
                f"a typed operand value, got {type(value).__name__}"
            )
        _validate_binding_operand_dict(value, binding_name=name, stage_name=stage_name)
        source_order = all_names[name]
        for path, kinds in _iter_reference_operands(value):
            root = str(path[0])
            if root in WS3_BINDING_ROOT_NAMES:
                # WS-3 reference: resolved at runtime through the single
                # resolver chain via marker reconstruction.
                continue
            if root in declared:
                if any(kind in ("index", "computed_index") for kind in kinds):
                    raise ValueError(
                        f"Lexical binding '{name}' in stage '{stage_name}' "
                        f"references binding '{root}' with an index segment; "
                        "lexical values are scalar at D2-L3 and index segments "
                        "on lexical references are not authorised"
                    )
                continue
            if root in all_names:
                raise ValueError(
                    f"Lexical binding '{name}' in stage '{stage_name}' "
                    f"forward-references binding '{root}' (declared later in "
                    "the same scope); forward references and cyclic lexical "
                    "dependencies are rejected explicitly (F-L3-36/F-L3-38)"
                )
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' references "
                f"undeclared name '{root}': not a lexical binding in this scope "
                "and not a WS-3 reference root ("
                + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
                + ") (F-L3-37)"
            )
        declared[name] = source_order
        result.append(
            BindingDeclIR(
                name=name,
                value=copy.deepcopy(value),
                source_order=source_order,
                kind=str(raw.get("kind", "let")),
            )
        )
    result.sort(key=lambda decl: (decl.source_order, decl.name))
    return result


# ==========================================================================
# WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): conditional execution
# construction. Condition-framed siblings of the D2-L3 binding helpers above
# so the closed operand-shape contract stays in one module. The condition
# messages are deliberately NOT the binding messages: L3 binding diagnostics
# are digest-stable and are never reworded here.
#
# Visibility contract (recorded D2-L4 design):
#   - top-level conditionals see the full stage lexical scope (the runtime
#     pre-pass evaluates every stage binding before any conditional;
#     binding_decls and if_statements carry separate source_order counters
#     so in-source interleaving is not reconstructible);
#   - branch statements see the enclosing scope plus the branch bindings
#     declared before their walk point; nested conditionals inherit the
#     branch visibility at their walk point (lazy evaluation);
#   - forward references within a scope are rejected (same L3 semantics);
#   - index segments on lexical references are rejected (lexical values are
#     scalar); WS-3 reference roots accept index segments (existing WS-3
#     numeric-segment compatibility, COMMISSION-02 §4).
# ==========================================================================


def _validate_condition_operand_dict(
    operand: Any, *, stage_name: str, conditional_path: str
) -> None:
    """Recursively validate a conditional's typed condition operand dict
    against the closed D2 operand shapes (literal/reference/expression).

    Condition-framed sibling of ``_validate_binding_operand_dict``: identical
    shape rules (including non-finite numeric rejection, IMP-09), condition-
    scoped messages. Raises ValueError on any shape violation.
    """
    if not isinstance(operand, dict):
        raise ValueError(
            f"Conditional '{conditional_path}' in stage '{stage_name}' "
            f"carries a non-dict condition operand ({type(operand).__name__})"
        )
    operand_type = operand.get("type")
    if operand_type == "literal":
        value_type = operand.get("value_type")
        if value_type not in _BINDING_LITERAL_VALUE_TYPES:
            raise ValueError(
                f"Conditional '{conditional_path}' in stage '{stage_name}' "
                f"has an unsupported condition literal value_type: {value_type!r}"
            )
        value = operand.get("value")
        if value_type == "null":
            if "value" not in operand or value is not None:
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a null condition literal with a non-null value"
                )
        elif value_type == "boolean":
            if not isinstance(value, bool):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a boolean condition literal whose value is not a bool"
                )
        elif value_type == "integer":
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has an integer condition literal whose value is not an integer"
                )
        elif value_type == "number":
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a numeric condition literal whose value is not a number"
                )
            if not math.isfinite(float(value)):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "carries a non-finite numeric condition literal: Chord "
                    "rejects NaN, infinity and out-of-range numeric values "
                    "(IMP-09, F-C21)"
                )
        elif value_type == "string":
            if not isinstance(value, str):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a string condition literal whose value is not a string"
                )
        return
    if operand_type == "reference":
        path = operand.get("path")
        if (
            not isinstance(path, list)
            or not path
            or not all(isinstance(segment, str) and segment.strip() for segment in path)
        ):
            raise ValueError(
                f"Conditional '{conditional_path}' in stage '{stage_name}' "
                "has a condition reference operand whose path is not a "
                "non-empty list of non-empty string segments"
            )
        kinds = operand.get("segment_kinds")
        if kinds is not None:
            if (
                not isinstance(kinds, list)
                or len(kinds) != len(path)
                or not all(kind in _BINDING_REFERENCE_SEGMENT_KINDS for kind in kinds)
            ):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a condition reference operand whose segment_kinds do "
                    "not match its path segments"
                )
        # WS-LE LE-M1: computed-index operand carriage (same contract as the
        # binding-operand validator; condition-scoped messages).
        index_operands = operand.get("index_operands")
        if index_operands is not None:
            if (
                not isinstance(index_operands, list)
                or len(index_operands) != len(path)
            ):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    "has a condition reference operand whose index_operands do "
                    "not match its path segments"
                )
            for index_operand in index_operands:
                if index_operand is None:
                    continue
                _validate_condition_operand_dict(
                    index_operand,
                    stage_name=stage_name,
                    conditional_path=conditional_path,
                )
        return
    if operand_type == "expression":
        op = operand.get("op")
        if op not in EXPRESSION_OPS:
            raise ValueError(
                f"Conditional '{conditional_path}' in stage '{stage_name}' "
                f"uses an unsupported condition expression operator: {op!r}"
            )
        operands = operand.get("operands")
        if not isinstance(operands, list) or not operands:
            raise ValueError(
                f"Conditional '{conditional_path}' in stage '{stage_name}' "
                "has a condition expression operand with an empty operand list"
            )
        for child in operands:
            _validate_condition_operand_dict(
                child,
                stage_name=stage_name,
                conditional_path=conditional_path,
            )
        return
    raise ValueError(
        f"Conditional '{conditional_path}' in stage '{stage_name}' has an "
        f"unsupported condition operand type: {operand_type!r}"
    )


def _classify_conditional_references(
    operand: Any,
    *,
    stage_name: str,
    conditional_path: str,
    what: str,
    visible_bindings: frozenset[str],
) -> None:
    """Classify every reference operand in a condition operand dict.

    WS-3 roots resolve at runtime through the single resolver chain (index
    segments included). Lexical roots must be visible in the evaluation
    scope at the conditional's walk point; forward references within the
    same scope and unknown names are rejected explicitly.
    """
    for path, kinds in _iter_reference_operands(operand):
        root = str(path[0])
        if root in WS3_BINDING_ROOT_NAMES:
            continue
        if root in visible_bindings:
            if any(kind in ("index", "computed_index") for kind in kinds):
                raise ValueError(
                    f"Conditional '{conditional_path}' in stage '{stage_name}' "
                    f"{what} references lexical binding '{root}' with an index "
                    "segment; lexical values are scalar and index segments on "
                    "lexical references are not authorised"
                )
            continue
        raise ValueError(
            f"Conditional '{conditional_path}' in stage '{stage_name}' {what} "
            f"references undeclared name '{root}': not a lexical binding "
            "visible at this conditional's evaluation point and not a WS-3 "
            "reference root ("
            + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
            + ") (F-C19)"
        )


def _build_branch_binding_decl(
    raw: Any,
    *,
    stage_name: str,
    conditional_path: str,
    visible_bindings: frozenset[str],
    declared: dict[str, int],
) -> BindingDeclIR:
    """Construct one branch-scope ``let`` binding, fail-closed.

    Branch scope rules mirror the stage scope (COMMISSION-02 §5.3/§5.4,
    F-L3-29..F-L3-38): reserved WS-3 roots and the runtime ``__`` prefix are
    rejected, names are unique within the branch scope, values are closed
    typed operand dicts, and reference operands must resolve to a WS-3 root,
    an enclosing-scope binding or an earlier binding in the same branch
    scope. Shadowing an outer binding is the authorised nested-scope form
    (F-L3-33/F-C26); duplicating a name within one branch scope is not.
    """
    name = raw.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError(
            f"Stage '{stage_name}' conditional '{conditional_path}' branch "
            "carries a lexical binding with an empty name"
        )
    name = name.strip()
    # WS-LE LE-M2: publication is stage-level in the commissioned minimum.
    # A define inside a conditional branch would publish into the execution
    # namespace from a branch body without a deterministic stage-scope
    # publication identity, so it is rejected at IR validation with a typed
    # code. Branch/lexical-scoped publication is a recorded successor
    # dependency, not a silent degradation to let.
    if raw.get("kind", "let") == "define":
        raise ValueError(
            f"definition.branch_publication_rejected: 'define' in stage "
            f"'{stage_name}' conditional '{conditional_path}' branch is not "
            "authorised — publication is stage-level in the commissioned "
            "minimum (WS-LE LE-M2); use 'let' for branch-local bindings or "
            "hoist the define to the stage body"
        )
    if name in WS3_BINDING_ROOT_NAMES:
        raise ValueError(
            f"Lexical binding '{name}' in stage '{stage_name}' conditional "
            f"'{conditional_path}' branch collides with a reserved WS-3 "
            "reference root (namespace separation, COMMISSION-02 §5.4); "
            "lexical names must not shadow: "
            + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
        )
    if name.startswith("__"):
        raise ValueError(
            f"Lexical binding '{name}' in stage '{stage_name}' conditional "
            f"'{conditional_path}' branch uses the reserved runtime '__' "
            "name prefix; reserved runtime channels are not author-addressable"
        )
    if name in declared:
        raise ValueError(
            f"Lexical binding '{name}' in stage '{stage_name}' conditional "
            f"'{conditional_path}' branch is declared more than once in the "
            "same lexical scope; bindings are immutable and unique per scope "
            "(COMMISSION-02 §5.3, F-L3-30)"
        )
    value = raw.get("value")
    if not isinstance(value, dict):
        raise ValueError(
            f"Lexical binding '{name}' in stage '{stage_name}' conditional "
            f"'{conditional_path}' branch must carry a typed operand value, "
            f"got {type(value).__name__}"
        )
    _validate_binding_operand_dict(value, binding_name=name, stage_name=stage_name)
    source_order = raw.get("source_order")
    if isinstance(source_order, bool) or not isinstance(source_order, int) or source_order < 0:
        source_order = 0
    # Reference classification: WS-3 roots pass through; lexical roots must
    # be visible (enclosing scopes or earlier in this branch scope).
    for path, kinds in _iter_reference_operands(value):
        root = str(path[0])
        if root in WS3_BINDING_ROOT_NAMES:
            continue
        if root in visible_bindings or root in declared:
            if any(kind in ("index", "computed_index") for kind in kinds):
                raise ValueError(
                    f"Lexical binding '{name}' in stage '{stage_name}' "
                    f"conditional '{conditional_path}' branch references "
                    f"binding '{root}' with an index segment; lexical values "
                    "are scalar and index segments on lexical references are "
                    "not authorised"
                )
            continue
        if root == name:
            raise ValueError(
                f"Lexical binding '{name}' in stage '{stage_name}' conditional "
                f"'{conditional_path}' branch forward-references itself; "
                "forward references and cyclic lexical dependencies are "
                "rejected explicitly (F-L3-36/F-L3-38)"
            )
        raise ValueError(
            f"Lexical binding '{name}' in stage '{stage_name}' conditional "
            f"'{conditional_path}' branch references undeclared name '{root}': "
            "not a lexical binding visible at this declaration point and not "
            "a WS-3 reference root ("
            + ", ".join(sorted(WS3_BINDING_ROOT_NAMES))
            + ") (F-L3-37)"
        )
    return BindingDeclIR(
        name=name,
        value=copy.deepcopy(value),
        source_order=source_order,
    )


# WS6-D D2-L2 (COMMISSION-02 §7, IMP-02/IMP-03): predicate and selection-
# policy carriage validation. Module-level helpers so both the IRBuilder and
# any future lowering surface share one closed operand-shape contract.
#
# Carriage is NOT policy execution: these validators prove that the carried
# payload is well-formed and typed; evaluation lives in
# chorais/runtime/uses_resolution.py and ambiguity is never silently
# resolved (L2-AC06). No arithmetic, no assignment, no side effects.
# ==========================================================================

_PREDICATE_LITERAL_VALUE_TYPES = frozenset({"integer", "number", "string", "boolean", "null"})


def _validate_predicate_operand_dict(operand: Any, alias: Any) -> None:
    """Recursively validate a typed predicate operand dict against the closed
    D2-L2 operand shapes (literal/reference/expression).

    Raises ValueError with a uses-entry-scoped message on any shape violation.
    """
    if not isinstance(operand, dict):
        raise ValueError(
            f"Predicate on uses entry '{alias}' contains a non-dict operand "
            f"({type(operand).__name__})"
        )
    operand_type = operand.get("type")
    if operand_type == "literal":
        value_type = operand.get("value_type")
        if value_type not in _PREDICATE_LITERAL_VALUE_TYPES:
            raise ValueError(
                f"Predicate on uses entry '{alias}' has unsupported literal "
                f"value_type: {value_type!r}"
            )
        if value_type == "null":
            if "value" not in operand or operand["value"] is not None:
                raise ValueError(
                    f"Predicate on uses entry '{alias}' has a null literal "
                    "with a non-null value"
                )
        elif value_type == "boolean":
            if not isinstance(operand.get("value"), bool):
                raise ValueError(
                    f"Predicate on uses entry '{alias}' has a boolean literal "
                    "whose value is not a bool"
                )
        elif value_type in {"integer", "number"}:
            value = operand.get("value")
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(
                    f"Predicate on uses entry '{alias}' has a numeric literal "
                    "whose value is not a number"
                )
        elif value_type == "string":
            if not isinstance(operand.get("value"), str):
                raise ValueError(
                    f"Predicate on uses entry '{alias}' has a string literal "
                    "whose value is not a string"
                )
        return
    if operand_type == "reference":
        path = operand.get("path")
        if (
            not isinstance(path, list)
            or not path
            or not all(isinstance(segment, str) and segment.strip() for segment in path)
        ):
            raise ValueError(
                f"Predicate on uses entry '{alias}' has a reference operand "
                "whose path is not a non-empty list of non-empty string segments"
            )
        return
    if operand_type == "expression":
        op = operand.get("op")
        if op not in EXPRESSION_OPS:
            raise ValueError(
                f"Predicate on uses entry '{alias}' uses unsupported expression "
                f"operator: {op!r}"
            )
        operands = operand.get("operands")
        if not isinstance(operands, list) or not operands:
            raise ValueError(
                f"Predicate on uses entry '{alias}' has an expression operand "
                "with an empty operand list"
            )
        for child in operands:
            _validate_predicate_operand_dict(child, alias)
        return
    raise ValueError(
        f"Predicate on uses entry '{alias}' has unsupported operand type: "
        f"{operand_type!r}"
    )


def _validate_versioned_policy_reference(policy: str, alias: Any) -> None:
    """Validate a versioned selection-policy reference (LANG-AP03/L2-AC04).

    The reference must be the canonical 'name@version' form with exactly one
    '@' separator and non-empty name and version components. No inline ranking
    and no policy execution occur here.
    """
    if policy.count("@") != 1:
        raise ValueError(
            f"Selection policy on uses entry '{alias}' must be a versioned "
            f"reference of the form name@version, got: {policy!r}"
        )
    name, version = policy.split("@", 1)
    if not name.strip() or not version.strip():
        raise ValueError(
            f"Selection policy on uses entry '{alias}' has an empty name or "
            f"version component: {policy!r}"
        )
