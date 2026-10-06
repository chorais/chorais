from __future__ import annotations

import unittest

from chord.ir.effective_builder import EffectiveIRBuilder, GovernanceValidationError
from chord.ir.types import (
    AssemblyIR,
    ChordFileIR,
    EdgeIR,
    GraphIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    NameVersionRef,
    NodeIR,
    PersonaIR,
    FilterCallIR,
    ReferenceIR,
    StringIR,
    UseIR,
)
from chord.ir.validator import IRValidator
from chord.validation.minor_validator import (
    MinorAdvancedFeatureError,
    MinorDisallowedConstructError,
    MinorInvalidImportError,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


def _minor_persona(cognition: dict[str, object]) -> PersonaIR:
    return PersonaIR(
        name="LitePersona",
        version="1.0",
        cognition=cognition,
        config={},
        profile="minor",
        profile_refs=["base@1.0"],
    )


def _major_persona(cognition: dict[str, object]) -> PersonaIR:
    return PersonaIR(
        name="FullPersona",
        version="1.0",
        cognition=cognition,
        config={},
        profile="major",
        profile_refs=["base@1.0"],
    )


def _assembly_with_node(
    *,
    profile: str,
    node: NodeIR,
    uses: list[UseIR] | None = None,
) -> AssemblyIR:
    graph = GraphIR(
        nodes={node.id: node},
        edges=[],
        directives=[],
        event_routes=[],
        error_routes=[],
    )
    return AssemblyIR(
        name="LiteAssembly",
        version="1.0",
        description="minimal",
        inputs={},
        outputs={},
        uses=uses or [],
        graph=graph,
        nodes={node.id: node},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
        profile=profile,
        profile_refs=["base@1.0"],
    )


def _base_node(*, args: dict[str, object] | None = None, execution: dict[str, object] | None = None) -> NodeIR:
    return NodeIR(
        id="n1",
        using=NameVersionRef(name="LitePersona", version="1.0"),
        args=args or {},
        routing={},
        providers={"provider": StringIR("openai")},
        models={},
        execution=execution or {},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _file_ir(
    *,
    personas: dict[str, PersonaIR] | None = None,
    assemblies: dict[str, AssemblyIR] | None = None,
) -> ChordFileIR:
    # C-category governance-hardened rewrite: explicit canonical profile/posture map.
    return ChordFileIR(
        personas=personas or {},
        clusters={},
        assemblies=assemblies or {},
        profiles=canonical_profiles(),
        postures=canonical_postures(),
        expansions={},
    )


class TestMinorProfileSemantics(unittest.TestCase):
    # C-category governance-hardened rewrite: legacy `profile=minor` is rejected by canonical profile resolution.

    def test_valid_minor_persona(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "style": StringIR("direct"),
                "tone": StringIR("neutral"),
                "persona_traits": ListIR([StringIR("clear")]),
                "memory": MapIR(entries={"enabled": StringIR("true"), "scope": StringIR("session")}),
                "safety": MapIR(
                    entries={
                        "allow": ListIR([StringIR("summarize")]),
                        "deny": ListIR([StringIR("secrets")]),
                    }
                ),
                "provider": StringIR("openai"),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        IRValidator().validate_file(file_ir)

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(file_ir).build_effective_persona(persona)

    def test_invalid_minor_persona_disallowed_field(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "reasoning_modality": StringIR("risk_averse"),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        with self.assertRaises(MinorAdvancedFeatureError):
            IRValidator().validate_file(file_ir)

    def test_valid_minor_assembly(self):
        persona = _minor_persona({"description": StringIR("base")})
        node = _base_node()
        assembly = _assembly_with_node(profile="minor", node=node)
        file_ir = _file_ir(
            personas={"LitePersona@1.0": persona},
            assemblies={"LiteAssembly@1.0": assembly},
        )
        IRValidator().validate_file(file_ir)

        with self.assertRaises(GovernanceValidationError):
            EffectiveIRBuilder(file_ir).build_effective_assembly(assembly)

    def test_invalid_minor_assembly_execution_flags_disallowed(self):
        persona = _minor_persona({"description": StringIR("base")})
        node = _base_node(execution={"timeout": StringIR("30s")})
        assembly = _assembly_with_node(profile="minor", node=node)
        file_ir = _file_ir(
            personas={"LitePersona@1.0": persona},
            assemblies={"LiteAssembly@1.0": assembly},
        )
        with self.assertRaises(MinorAdvancedFeatureError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_provider_config(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "provider": MapIR(entries={"name": StringIR("openai")}),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        with self.assertRaises(MinorAdvancedFeatureError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_tool_usage(self):
        persona = _minor_persona({"description": StringIR("base")})
        node = _base_node(args={"tools": ListIR([StringIR("calculator")])})
        assembly = _assembly_with_node(profile="minor", node=node)
        file_ir = _file_ir(
            personas={"LitePersona@1.0": persona},
            assemblies={"LiteAssembly@1.0": assembly},
        )
        with self.assertRaises(MinorDisallowedConstructError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_pipe_usage(self):
        persona = _minor_persona({"description": StringIR("base")})
        interpolation = InterpolationIR(
            reference=ReferenceIR(path=["user"]),
            pipes=[FilterCallIR(name="trim", args=[])],
        )
        node = _base_node(args={"prompt": InterpolatedStringIR(parts=["Hello ", interpolation])})
        assembly = _assembly_with_node(profile="minor", node=node)
        file_ir = _file_ir(
            personas={"LitePersona@1.0": persona},
            assemblies={"LiteAssembly@1.0": assembly},
        )
        with self.assertRaises(MinorDisallowedConstructError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_imports(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "plugin_imports": ListIR([StringIR("plugins.tools@1.0")]),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        with self.assertRaises(MinorInvalidImportError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_memory_fields(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "memory": MapIR(entries={"enabled": StringIR("true"), "ttl": StringIR("10m")}),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        with self.assertRaises(MinorAdvancedFeatureError):
            IRValidator().validate_file(file_ir)

    def test_disallowed_minor_safety_fields(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "safety": MapIR(entries={"allow": ListIR([StringIR("read")]), "risk_level": StringIR("high")}),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        with self.assertRaises(MinorAdvancedFeatureError):
            IRValidator().validate_file(file_ir)

    def test_valid_minor_with_allowed_fields_passes(self):
        persona = _minor_persona(
            {
                "description": StringIR("minimal"),
                "style": StringIR("direct"),
                "tone": StringIR("neutral"),
                "persona_traits": ListIR([StringIR("clear")]),
                "provider": StringIR("openai"),
                "memory": MapIR(entries={"enabled": StringIR("true"), "scope": StringIR("session")}),
                "safety": MapIR(
                    entries={
                        "allow": ListIR([StringIR("summarize")]),
                        "deny": ListIR([StringIR("secrets")]),
                    }
                ),
            }
        )
        file_ir = _file_ir(personas={"LitePersona@1.0": persona})
        IRValidator().validate_file(file_ir)

    def test_full_profile_artifact_unaffected(self):
        persona = _major_persona(
            {
                "description": StringIR("full"),
                "reasoning_modality": StringIR("risk_averse"),
            }
        )
        file_ir = _file_ir(personas={"FullPersona@1.0": persona})
        IRValidator().validate_file(file_ir)

    def test_minor_uses_non_expansion_rejected(self):
        persona = _minor_persona({"description": StringIR("base")})
        node = _base_node()
        assembly = _assembly_with_node(
            profile="minor",
            node=node,
            uses=[UseIR(kind="persona", name="LitePersona", version="1.0", alias="p")],
        )
        file_ir = _file_ir(
            personas={"LitePersona@1.0": persona},
            assemblies={"LiteAssembly@1.0": assembly},
        )
        with self.assertRaises(MinorInvalidImportError):
            IRValidator().validate_file(file_ir)


if __name__ == "__main__":
    unittest.main()
