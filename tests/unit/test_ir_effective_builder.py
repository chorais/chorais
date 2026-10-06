import copy
import unittest
from dataclasses import dataclass

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.effective_builder import (
    AmbiguousOverrideTargetError,
    AliasResolutionError,
    EffectiveIRBuilderError,
    MetadataPropagationError,
    OverrideResolutionError,
    ReferenceResolutionError,
    InvalidReferencePathError,
    InvalidOverrideFieldTypeError,
    ReferenceToNonValueError,
    ResolutionContext,
    ScenaArtifactDeniedError,
    ScenaArtifactFilterConflictError,
    ScenaArtifactMissingError,
    UnknownAliasReferenceError,
    UnknownNameVersionRefError,
    UnknownReferenceResolutionError,
    UnknownOverrideTargetError,
)
from chord.ir.types import (
    AllowIR,
    AssemblyRefIR,
    ArtifactPatternIR,
    AssemblyIR,
    BooleanIR,
    ChordFileIR,
    ClusterIR,
    DependencyIR,
    DenyIR,
    AssemblyEffectiveIR,
    ExpansionIR,
    GraphDirectiveIR,
    HeredocIR,
    IngressEntryIR,
    IngressIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MetadataIR,
    MemoryConfigIR,
    NameVersionRef,
    MapIR,
    NodeIR,
    NumberIR,
    OverrideIR,
    FilterCallIR,
    PersonaIR,
    ProviderConfigIR,
    ReferenceIR,
    RegistryOverlayIR,
    ResourceCategoryIR,
    ResourcesIR,
    NormalizedGraph,
    RunChorusIR,
    ScenaEffectiveIR,
    ScenaIR,
    SafetyConfigIR,
    StringIR,
    UseIR,
    GraphIR,
    ChorusIR,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


def _builder(file_ir: ChordFileIR) -> EffectiveIRBuilder:
    # C-category governance-hardened rewrite: supply canonical profile/posture map explicitly.
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    if "Analyst@1.0" not in patched.personas:
        patched.personas["Analyst@1.0"] = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={},
            profile_refs=["base@1.0"],
        )
    return EffectiveIRBuilder(patched)


def _minimal_graph() -> GraphIR:
    return GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[])


def _minimal_assembly() -> AssemblyIR:
    return AssemblyIR(
        name="Main",
        version="1.0",
        profile="base@1.0",
        profile_refs=["base@1.0"],
        description="demo",
        inputs={"q": StringIR("hello")},
        outputs={"result": ReferenceIR(path=["n1", "out"])},
        uses=[UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")],
        graph=_minimal_graph(),
        nodes={
            "n1": NodeIR(
                id="n1",
                using="analyst",
                args={},
                routing={},
                providers={},
                models={},
                execution={},
                memory={},
                generic_blocks={},
                hooks={},
                signals={},
            )
        },
        overrides=[],
        hooks={},
        signals={},
        memory={"scope": StringIR("session")},
        metadata={"owner": StringIR("team")},
    )


def _minimal_node(node_id: str = "n1", using: str | NameVersionRef = "analyst") -> NodeIR:
    return NodeIR(
        id=node_id,
        using=using,
        args={},
        routing={},
        providers={},
        models={},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


@dataclass
class _ScenaRegistry:
    choruses: dict[str, ChorusIR]

    def get_chorus(self, key: str) -> ChorusIR | None:
        return self.choruses.get(key)


class TestEffectiveIRBuilderSkeleton(unittest.TestCase):
    def test_init_stores_file_ir(self):
        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={})
        builder = EffectiveIRBuilder(file_ir)
        self.assertIs(builder.file_ir, file_ir)

    def test_get_expansions_preserves_expansion_ir(self):
        expansion = ExpansionIR(
            name="BaseDefaults",
            version="1.0",
            category="general",
            fields={"description": StringIR("defaults")},
            uses=[],
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            expansions={"general:BaseDefaults@1.0": expansion},
        )
        builder = _builder(file_ir)

        copied = builder.get_expansions()
        self.assertIn("general:BaseDefaults@1.0", copied)
        self.assertEqual(copied["general:BaseDefaults@1.0"].name, "BaseDefaults")
        self.assertIsNot(copied["general:BaseDefaults@1.0"], expansion)

    def test_build_effective_persona_merges_cognition_and_config(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={"a": StringIR("cognition")},
            config={"b": StringIR("config")},
        )
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_persona(persona_ir)

        self.assertEqual(effective.name, "Analyst")
        self.assertEqual(effective.version, "1.0")
        self.assertIn("a", effective.fields)
        self.assertIn("b", effective.fields)

    def test_merge_cognition_and_config_config_overrides_collision(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        merged = builder.merge_cognition_and_config(
            cognition={"mode": StringIR("cognition")},
            config={"mode": StringIR("config")},
        )

        self.assertEqual(merged["mode"].value, "config")

    def test_merge_cognition_and_config_allows_missing_maps(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        merged_left_missing = builder.merge_cognition_and_config(None, {"k": StringIR("v")})
        merged_right_missing = builder.merge_cognition_and_config({"k": StringIR("v")}, None)

        self.assertEqual(merged_left_missing["k"].value, "v")
        self.assertEqual(merged_right_missing["k"].value, "v")

    def test_merge_cognition_and_config_merges_nested_mapir_recursively(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        merged = builder.merge_cognition_and_config(
            cognition={
                "memory": MapIR(
                    entries={
                        "scope": StringIR("local"),
                        "ttl": StringIR("10"),
                    }
                )
            },
            config={
                "memory": MapIR(
                    entries={
                        "scope": StringIR("global"),
                        "cache": StringIR("on"),
                    }
                )
            },
        )

        self.assertIsInstance(merged["memory"], MapIR)
        mem = merged["memory"]
        self.assertEqual(mem.entries["scope"].value, "global")
        self.assertEqual(mem.entries["ttl"].value, "10")
        self.assertEqual(mem.entries["cache"].value, "on")

    def test_merge_cognition_and_config_preserves_metadata_nested_merge(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        merged = builder.merge_cognition_and_config(
            cognition={"metadata": MapIR(entries={"owner": StringIR("team-a")})},
            config={"metadata": MapIR(entries={"owner": StringIR("team-b"), "region": StringIR("us")})},
        )

        self.assertIsInstance(merged["metadata"], MapIR)
        meta = merged["metadata"]
        self.assertEqual(meta.entries["owner"].value, "team-b")
        self.assertEqual(meta.entries["region"].value, "us")

    def test_apply_overrides_applies_in_order_and_replaces(self):
        base = {"x": StringIR("base"), "y": StringIR("base-y")}
        overrides = [
            OverrideIR(
                target_kind="persona",
                target_name="Analyst",
                target_version="1.0",
                fields={"x": StringIR("first"), "z": StringIR("first-z")},
            ),
            OverrideIR(
                target_kind="persona",
                target_name="Analyst",
                target_version="1.0",
                fields={"x": StringIR("second")},
            ),
        ]
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        result = builder.apply_overrides(base, overrides)

        self.assertEqual(result["x"].value, "second")
        self.assertEqual(result["y"].value, "base-y")
        self.assertEqual(result["z"].value, "first-z")

    def test_build_effective_cluster_merges_cognition_and_config(self):
        cluster_ir = ClusterIR(
            name="Debate",
            version="2.0",
            cognition={"style": StringIR("dialectic")},
            config={"temperature": StringIR("low")},
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={"Debate@2.0": cluster_ir},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_cluster(cluster_ir)

        self.assertEqual(effective.name, "Debate")
        self.assertEqual(effective.version, "2.0")
        self.assertIn("style", effective.fields)
        self.assertIn("temperature", effective.fields)

    def test_resolve_persona_override_by_name_and_name_version(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], name="Analyst", version="1.0", cognition={}, config={})
        overrides = [
            OverrideIR(
                target_kind="persona",
                target_name="Analyst",
                target_version=None,
                fields={"a": StringIR("name-only")},
            ),
            OverrideIR(
                target_kind="persona",
                target_name="Analyst",
                target_version="1.0",
                fields={"b": StringIR("name-version")},
            ),
        ]
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        matched = builder.resolve_persona_overrides(persona_ir, overrides)

        self.assertEqual(len(matched), 2)

    def test_resolve_cluster_override_by_name_and_name_version(self):
        cluster_ir = ClusterIR(name="Debate", version="2.0", cognition={}, config={})
        overrides = [
            OverrideIR(
                target_kind="cluster",
                target_name="Debate",
                target_version=None,
                fields={"a": StringIR("name-only")},
            ),
            OverrideIR(
                target_kind="cluster",
                target_name="Debate",
                target_version="2.0",
                fields={"b": StringIR("name-version")},
            ),
        ]
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        matched = builder.resolve_cluster_overrides(cluster_ir, overrides)

        self.assertEqual(len(matched), 2)

    def test_resolve_untyped_override_unknown_target_raises(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], name="Analyst", version="1.0", cognition={}, config={})
        overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Missing",
                target_version="1.0",
                fields={"x": StringIR("v")},
            )
        ]
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        with self.assertRaises(UnknownOverrideTargetError):
            builder.resolve_persona_overrides(persona_ir, overrides)

    def test_resolve_untyped_override_ambiguous_target_raises(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], name="Shared", version="1.0", cognition={}, config={})
        cluster_ir = ClusterIR(name="Shared", version="1.0", cognition={}, config={})
        overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Shared",
                target_version="1.0",
                fields={"x": StringIR("v")},
            )
        ]
        file_ir = ChordFileIR(
            personas={"Shared@1.0": persona_ir},
            clusters={"Shared@1.0": cluster_ir},
            assemblies={},
        )
        builder = _builder(file_ir)

        with self.assertRaises(AmbiguousOverrideTargetError):
            builder.resolve_persona_overrides(persona_ir, overrides)

    def test_apply_overrides_invalid_field_type_raises(self):
        # type: ignore[dict-item]
        bad_override = OverrideIR(
            target_kind="persona",
            target_name="Analyst",
            target_version="1.0",
            fields={"bad": "raw"},
        )
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        with self.assertRaises(InvalidOverrideFieldTypeError):
            builder.apply_overrides({"x": StringIR("ok")}, [bad_override])

    def test_build_effective_assembly_returns_effective_ir(self):
        assembly_ir = _minimal_assembly()
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], 
                    name="Analyst", version="1.0", cognition={}, config={}
                )
            },
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        self.assertIsInstance(effective, AssemblyEffectiveIR)
        self.assertEqual(effective.name, "Main")
        self.assertIn("analyst", effective.uses)
        self.assertIsInstance(effective.uses["analyst"], NameVersionRef)
        self.assertTrue(effective.overrides_applied)

    def test_resolve_uses_alias_to_name_version_ref(self):
        assembly_ir = _minimal_assembly()
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], 
                    name="Analyst", version="1.0", cognition={}, config={}
                )
            },
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        resolved = builder.resolve_uses(assembly_ir)

        self.assertIn("analyst", resolved)
        self.assertEqual(resolved["analyst"].name, "Analyst")
        self.assertEqual(resolved["analyst"].version, "1.0")

    def test_resolve_uses_unknown_name_version_ref_raises(self):
        assembly_ir = _minimal_assembly()
        assembly_ir.uses = [UseIR(kind="persona", name="Ghost", version="9.9", alias="ghost")]
        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={})
        builder = _builder(file_ir)

        with self.assertRaises(UnknownNameVersionRefError):
            builder.resolve_uses(assembly_ir)

    def test_build_effective_assembly_resolves_node_alias_using(self):
        assembly_ir = _minimal_assembly()
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}

        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], 
                    name="Analyst", version="1.0", cognition={}, config={}
                )
            },
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        self.assertIsInstance(effective.nodes["n1"].using, NameVersionRef)
        self.assertEqual(effective.nodes["n1"].using.name, "Analyst")

    def test_resolve_node_using_alias_resolves_via_uses(self):
        node = _minimal_node("n1", "analyst")
        uses = {"analyst": NameVersionRef(name="Analyst", version="1.0")}
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        resolved = builder.resolve_node_using(node, uses)

        self.assertIsInstance(resolved, NameVersionRef)
        self.assertEqual(resolved.name, "Analyst")
        self.assertEqual(resolved.version, "1.0")

    def test_resolve_node_using_name_version_ref_validates_existence(self):
        node = _minimal_node("n1", NameVersionRef(name="Analyst", version="1.0"))
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        resolved = builder.resolve_node_using(node, uses={})

        self.assertEqual(resolved.name, "Analyst")
        self.assertEqual(resolved.version, "1.0")

    def test_resolve_node_using_unknown_alias_raises(self):
        node = _minimal_node("n1", "missing_alias")
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        with self.assertRaises(UnknownAliasReferenceError):
            builder.resolve_node_using(node, uses={})

    def test_resolve_node_using_unknown_alias_is_alias_resolution_error(self):
        node = _minimal_node("n1", "missing_alias")
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        with self.assertRaises(AliasResolutionError):
            builder.resolve_node_using(node, uses={})

    def test_resolve_node_using_unknown_name_version_ref_raises(self):
        node = _minimal_node("n1", NameVersionRef(name="Missing", version="9.9"))
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))

        with self.assertRaises(UnknownNameVersionRefError):
            builder.resolve_node_using(node, uses={})

    def test_merge_node_fields_node_overrides_defaults(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        node = _minimal_node("n1", NameVersionRef(name="Analyst", version="1.0"))
        node.args = {"tone": StringIR("node")}
        node.memory = {"ttl": StringIR("5")}

        persona_fields = {
            "args": MapIR(entries={"tone": StringIR("persona"), "style": StringIR("brief")}),
            "memory": MapIR(entries={"ttl": StringIR("10")}),
        }
        cluster_fields = {
            "args": MapIR(entries={"style": StringIR("cluster")}),
        }

        merged = builder.merge_node_fields(node, persona_fields, cluster_fields)

        self.assertEqual(merged.args["tone"].value, "node")
        self.assertEqual(merged.args["style"].value, "cluster")
        self.assertEqual(merged.memory["ttl"].value, "5")

    def test_merge_node_fields_inherits_missing_blocks(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        node = _minimal_node("n1", NameVersionRef(name="Analyst", version="1.0"))
        node.args = {}

        persona_fields = {
            "args": MapIR(entries={"tone": StringIR("formal")}),
            "routing": MapIR(entries={"mode": StringIR("fanout")}),
        }

        merged = builder.merge_node_fields(node, persona_fields, None)

        self.assertEqual(merged.args["tone"].value, "formal")
        self.assertEqual(merged.routing["mode"].value, "fanout")

    def test_merge_node_fields_preserves_generic_blocks(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        node = _minimal_node("n1", NameVersionRef(name="Analyst", version="1.0"))
        node.generic_blocks = {"custom": {"x": StringIR("y")}}

        merged = builder.merge_node_fields(node, {}, {})

        self.assertEqual(merged.generic_blocks["custom"]["x"].value, "y")

    def test_resolve_value_alias_reference_to_persona_field(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={"tone": StringIR("formal")},
            config={},
        )
        builder = _builder(
            ChordFileIR(personas={"Analyst@1.0": persona_ir}, clusters={}, assemblies={})
        )
        context = ResolutionContext(
            assembly_inputs={},
            node_ids=set(),
            uses={"analyst": NameVersionRef(name="Analyst", version="1.0")},
            alias_fields={"analyst": {"tone": StringIR("formal")}},
        )

        resolved = builder.resolve_value(ReferenceIR(path=["analyst", "tone"]), context)

        self.assertIsInstance(resolved, ReferenceIR)
        self.assertEqual(resolved.path, ["Analyst@1.0", "tone"])

    def test_resolve_value_invalid_reference_path_raises(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={}, node_ids=set(), uses={}, alias_fields={}
        )

        with self.assertRaises(InvalidReferencePathError):
            builder.resolve_value(ReferenceIR(path=[]), context)

    def test_resolve_value_invalid_reference_path_is_reference_resolution_error(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={}, node_ids=set(), uses={}, alias_fields={}
        )

        with self.assertRaises(ReferenceResolutionError):
            builder.resolve_value(ReferenceIR(path=[]), context)

    def test_resolve_value_unknown_reference_raises(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={}, node_ids=set(), uses={}, alias_fields={}
        )

        with self.assertRaises(UnknownReferenceResolutionError):
            builder.resolve_value(ReferenceIR(path=["missing", "x"]), context)

    def test_resolve_value_reference_to_non_value_raises(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={},
            node_ids=set(),
            uses={"analyst": NameVersionRef(name="Analyst", version="1.0")},
            alias_fields={"analyst": {"tone": StringIR("formal")}},
        )

        with self.assertRaises(ReferenceToNonValueError):
            builder.resolve_value(ReferenceIR(path=["analyst"]), context)

    def test_resolve_value_interpolated_string_resolves_interpolations(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={"query": StringIR("x")},
            node_ids=set(),
            uses={},
            alias_fields={},
        )
        value = InterpolatedStringIR(
            parts=[
                "Q:",
                InterpolationIR(
                    reference=ReferenceIR(path=["inputs", "query"]), format=None
                ),
            ]
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, InterpolatedStringIR)
        interp = resolved.parts[1]
        self.assertIsInstance(interp, InterpolationIR)
        self.assertEqual(interp.reference.path, ["inputs", "query"])

    def test_resolve_value_applies_single_pipe_in_interpolation(self):
        ir_builder = IRBuilder()
        value = ir_builder.convert_string('${"hello" | upper}')
        self.assertIsInstance(value, InterpolatedStringIR)

        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={},
            node_ids=set(),
            uses={},
            alias_fields={},
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "HELLO")

    def test_resolve_value_applies_chained_pipes_in_interpolation(self):
        ir_builder = IRBuilder()
        value = ir_builder.convert_string('${"a,b,c" | split(",") | join("-")}')
        self.assertIsInstance(value, InterpolatedStringIR)

        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={},
            node_ids=set(),
            uses={},
            alias_fields={},
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, "a-b-c")

    def test_resolve_value_format_shorthand_still_applies(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={
                "data": MapIR(entries={"a": NumberIR(1)}),
            },
            node_ids=set(),
            uses={},
            alias_fields={},
        )
        value = InterpolatedStringIR(
            parts=[
                InterpolationIR(
                    reference=ReferenceIR(path=["inputs", "data"]),
                    format="json",
                )
            ]
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, StringIR)
        self.assertEqual(resolved.value, '{"a":1}')

    def test_resolve_value_format_shorthand_is_preserved_when_not_static(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={},
            node_ids={"n1"},
            uses={},
            alias_fields={},
        )
        value = InterpolatedStringIR(
            parts=[
                InterpolationIR(
                    reference=ReferenceIR(path=["n1", "out"]),
                    format="yaml",
                )
            ]
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, InterpolatedStringIR)
        interp = resolved.parts[0]
        self.assertIsInstance(interp, InterpolationIR)
        self.assertEqual(interp.format, "yaml")
        self.assertEqual(interp.pipes, [])

    def test_resolve_value_structured_pipes_do_not_set_format_on_unresolved(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={},
            node_ids={"n1"},
            uses={},
            alias_fields={},
        )
        value = InterpolatedStringIR(
            parts=[
                InterpolationIR(
                    reference=ReferenceIR(path=["n1", "out"]),
                    pipes=[FilterCallIR(name="upper", args=[])],
                )
            ]
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, InterpolatedStringIR)
        interp = resolved.parts[0]
        self.assertIsInstance(interp, InterpolationIR)
        self.assertIsNone(interp.format)
        self.assertEqual(len(interp.pipes), 1)
        self.assertEqual(interp.pipes[0].name, "upper")

    def test_resolve_value_heredoc_resolves_interpolations_unless_raw(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={"query": StringIR("x")},
            node_ids=set(),
            uses={},
            alias_fields={},
        )

        cooked = HeredocIR(
            tag=None,
            raw=False,
            terminator="EOF",
            content="hello",
            interpolations=[ReferenceIR(path=["inputs", "query"])],
        )
        raw = HeredocIR(
            tag=None,
            raw=True,
            terminator="EOF",
            content="hello",
            interpolations=[ReferenceIR(path=["missing", "x"])],
        )

        resolved_cooked = builder.resolve_value(cooked, context)
        resolved_raw = builder.resolve_value(raw, context)

        self.assertEqual(resolved_cooked.interpolations[0].path, ["inputs", "query"])
        self.assertEqual(resolved_raw.interpolations[0].path, ["missing", "x"])

    def test_resolve_value_recursive_list_and_map(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        context = ResolutionContext(
            assembly_inputs={"query": StringIR("x")},
            node_ids={"n1"},
            uses={},
            alias_fields={},
        )
        value = ListIR(
            items=[
                MapIR(entries={"a": ReferenceIR(path=["inputs", "query"])}),
                ReferenceIR(path=["n1", "out"]),
            ]
        )

        resolved = builder.resolve_value(value, context)

        self.assertIsInstance(resolved, ListIR)
        self.assertEqual(resolved.items[0].entries["a"].path, ["inputs", "query"])
        self.assertEqual(resolved.items[1].path, ["n1", "out"])

    def test_build_effective_assembly_merges_node_defaults_from_persona(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={
                "args": MapIR(entries={"tone": StringIR("formal")}),
                "memory": MapIR(entries={"scope": StringIR("session")}),
            },
            config={},
        )
        assembly_ir = _minimal_assembly()
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        self.assertEqual(effective.nodes["n1"].args["tone"].value, "formal")
        self.assertEqual(effective.nodes["n1"].memory["scope"].value, "session")

    def test_propagate_metadata_precedence_node_overrides_all(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        assembly_ir = _minimal_assembly()
        assembly_ir.metadata = {"owner": StringIR("assembly")}
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly_ir.nodes["n1"].generic_blocks = {
            "metadata": {"owner": StringIR("node"), "trace": StringIR("on")}
        }

        persona_fields = {"metadata": MapIR(entries={"owner": StringIR("persona")})}
        cluster_fields = {"metadata": MapIR(entries={"owner": StringIR("cluster")})}

        propagated = builder.propagate_metadata(assembly_ir, persona_fields, cluster_fields)

        self.assertEqual(propagated["nodes"]["n1"]["owner"].value, "node")
        self.assertEqual(propagated["nodes"]["n1"]["trace"].value, "on")

    def test_propagate_metadata_respects_metadata_propagation_rules(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        assembly_ir = _minimal_assembly()
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}

        persona_fields = {
            "metadata": MapIR(
                entries={"owner": StringIR("persona"), "region": StringIR("eu")}
            ),
            "metadata_propagation": MapIR(
                entries={
                    "include": ListIR(items=[StringIR("owner")]),
                    "exclude": ListIR(items=[StringIR("region")]),
                }
            ),
        }

        propagated = builder.propagate_metadata(assembly_ir, persona_fields, None)

        self.assertIn("owner", propagated["nodes"]["n1"])
        self.assertNotIn("region", propagated["nodes"]["n1"])

    def test_propagate_metadata_conflicting_include_exclude_raises(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        assembly_ir = _minimal_assembly()
        assembly_ir.metadata = {}
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}
        persona_fields = {
            "metadata": MapIR(entries={"owner": StringIR("persona")}),
            "metadata_propagation": MapIR(
                entries={
                    "include": ListIR(items=[StringIR("owner")]),
                    "exclude": ListIR(items=[StringIR("owner")]),
                }
            ),
        }

        with self.assertRaises(MetadataPropagationError):
            builder.propagate_metadata(assembly_ir, persona_fields, None)

    def test_propagate_metadata_disabled_rule_blocks_source(self):
        builder = _builder(ChordFileIR(personas={}, clusters={}, assemblies={}))
        assembly_ir = _minimal_assembly()
        assembly_ir.metadata = {}
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}
        persona_fields = {
            "metadata": MapIR(entries={"owner": StringIR("persona")}),
            "metadata_propagation": MapIR(
                entries={"enabled": BooleanIR(False)}
            ),
        }

        propagated = builder.propagate_metadata(assembly_ir, persona_fields, None)

        self.assertNotIn("owner", propagated["nodes"]["n1"])

    def test_build_effective_assembly_propagates_metadata_to_node_and_graph(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={"metadata": MapIR(entries={"persona_tag": StringIR("p")})},
            config={},
        )
        assembly_ir = _minimal_assembly()
        assembly_ir.metadata = {"assembly_tag": StringIR("a")}
        assembly_ir.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly_ir.nodes["n1"].generic_blocks = {
            "metadata": {"node_tag": StringIR("n")}
        }
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        node_meta = effective.nodes["n1"].generic_blocks["metadata"]
        self.assertEqual(node_meta["persona_tag"].value, "p")
        self.assertEqual(node_meta["assembly_tag"].value, "a")
        self.assertEqual(node_meta["node_tag"].value, "n")
        self.assertIn("graph_metadata", effective.metadata)

    def test_override_target_error_is_override_resolution_error(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], name="Analyst", version="1.0", cognition={}, config={})
        overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Missing",
                target_version="1.0",
                fields={"x": StringIR("v")},
            )
        ]
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        with self.assertRaises(OverrideResolutionError):
            builder.resolve_persona_overrides(persona_ir, overrides)

    def test_build_effective_assembly_replaces_graph_with_normalized_graph(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={"tone": StringIR("formal")},
            config={},
        )
        assembly_ir = _minimal_assembly()
        assembly_ir.graph.directives = [
            GraphDirectiveIR(
                name="bind",
                reference=ReferenceIR(path=["analyst", "tone"]),
                params={"mode": StringIR("strict")},
            )
        ]
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        effective = builder.build_effective_assembly(assembly_ir)

        self.assertIsInstance(effective.graph, NormalizedGraph)
        self.assertEqual(effective.graph.nodes, ["n1"])
        self.assertEqual(effective.graph.adjacency["n1"], [])

    def test_build_effective_assembly_unknown_alias_raises(self):
        assembly_ir = _minimal_assembly()
        assembly_ir.nodes = {"n1": _minimal_node("n1", "missing_alias")}

        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], 
                    name="Analyst", version="1.0", cognition={}, config={}
                )
            },
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        with self.assertRaises(UnknownAliasReferenceError):
            builder.build_effective_assembly(assembly_ir)

    def test_build_effective_assembly_unknown_name_version_ref_raises(self):
        assembly_ir = _minimal_assembly()
        assembly_ir.uses = []
        assembly_ir.nodes = {
            "n1": _minimal_node(
                "n1", NameVersionRef(name="MissingPersona", version="9.9")
            )
        }

        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(profile_refs=["chorais@1.0"], 
                    name="Analyst", version="1.0", cognition={}, config={}
                )
            },
            clusters={},
            assemblies={},
        )
        builder = _builder(file_ir)

        with self.assertRaises(UnknownNameVersionRefError):
            builder.build_effective_assembly(assembly_ir)

    def test_builder_does_not_mutate_source_ir(self):
        persona_ir = PersonaIR(profile_refs=["chorais@1.0"], 
            name="Analyst",
            version="1.0",
            cognition={"a": StringIR("cognition")},
            config={"b": StringIR("config")},
        )
        cluster_ir = ClusterIR(
            name="Debate",
            version="2.0",
            cognition={"style": StringIR("dialectic")},
            config={"temperature": StringIR("low")},
        )
        assembly_ir = _minimal_assembly()
        before_persona = copy.deepcopy(persona_ir)
        before_cluster = copy.deepcopy(cluster_ir)
        before_assembly = copy.deepcopy(assembly_ir)

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": persona_ir},
            clusters={"Debate@2.0": cluster_ir},
            assemblies={},
        )
        builder = _builder(file_ir)

        builder.build_effective_persona(persona_ir)
        builder.build_effective_cluster(cluster_ir)
        builder.build_effective_assembly(assembly_ir)

        self.assertEqual(persona_ir, before_persona)
        self.assertEqual(cluster_ir, before_cluster)
        self.assertEqual(assembly_ir, before_assembly)


class TestBuildChorusEffectiveIR(unittest.TestCase):
    def _make_persona(self, name="Analyst", version="1.0") -> PersonaIR:
        return PersonaIR(profile_refs=["chorais@1.0"], 
            name=name,
            version=version,
            cognition={"model": StringIR("gpt-4")},
            config={},
        )

    def _make_assembly(self, name="CoreAssembly", version="1.0") -> AssemblyIR:
        persona = self._make_persona()
        return AssemblyIR(
            name=name,
            version=version,
            description=None,
            inputs={},
            outputs={},
            uses=[UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")],
            graph=GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
        )

    def _make_file_ir(self, assemblies=None, personas=None) -> ChordFileIR:
        return ChordFileIR(
            personas=personas if personas is not None else {"Analyst@1.0": self._make_persona()},
            clusters={},
            assemblies=assemblies if assemblies is not None else {"CoreAssembly@1.0": self._make_assembly()},
        )

    def _make_chorus_ir(self, assemblies_irmap=None, routing=None, providers=None,
                         memory=None, safety=None, execution=None):
        from chord.ir.types import AssemblyRefIR, ChorusIR, RoutingIR, ProviderConfigIR
        from chord.ir.types import MemoryConfigIR, SafetyConfigIR, ExecutionFlagsIR
        asm = assemblies_irmap or {"primary": AssemblyRefIR(alias="primary", name="CoreAssembly", version="1.0")}
        return ChorusIR(
            name="MyChorus",
            version="1.0",
            assemblies=asm,
            routing=RoutingIR(values=routing) if routing else None,
            providers=ProviderConfigIR(values=providers) if providers else None,
            memory=MemoryConfigIR(values=memory) if memory else None,
            safety=SafetyConfigIR(values=safety) if safety else None,
            execution=ExecutionFlagsIR(values=execution) if execution else None,
        )

    def test_builds_chorus_effective_ir_minimal(self):
        from chord.ir.types import ChorusEffectiveIR, AssemblyEffectiveIR
        file_ir = self._make_file_ir()
        builder = _builder(file_ir)
        chorus_ir = self._make_chorus_ir()
        result = builder.build_chorus_effective_ir(chorus_ir)
        self.assertIsInstance(result, ChorusEffectiveIR)
        self.assertEqual(result.name, "MyChorus")
        self.assertEqual(result.version, "1.0")
        self.assertIn("primary", result.assemblies)
        self.assertIsInstance(result.assemblies["primary"], AssemblyEffectiveIR)
        self.assertEqual(result.assemblies["primary"].name, "CoreAssembly")

    def test_builds_chorus_effective_ir_empty_config_blocks(self):
        file_ir = self._make_file_ir()
        builder = _builder(file_ir)
        chorus_ir = self._make_chorus_ir()
        result = builder.build_chorus_effective_ir(chorus_ir)
        self.assertEqual(result.routing, {})
        self.assertEqual(result.providers, {})
        self.assertEqual(result.memory, {})
        self.assertEqual(result.safety, {})
        self.assertEqual(result.execution, {})
        self.assertEqual(result.metadata, {})

    def test_builds_chorus_effective_ir_with_config_blocks(self):
        from chord.ir.types import ChorusEffectiveIR
        file_ir = self._make_file_ir()
        builder = _builder(file_ir)
        chorus_ir = self._make_chorus_ir(
            routing={"default": StringIR("primary")},
            memory={"enabled": BooleanIR(True)},
        )
        result = builder.build_chorus_effective_ir(chorus_ir)
        self.assertIn("default", result.routing)
        self.assertIsInstance(result.routing["default"], StringIR)
        self.assertIn("enabled", result.memory)

    def test_chorus_effective_ir_raises_for_missing_assembly(self):
        from chord.ir.effective_builder import EffectiveIRBuilderError
        file_ir = self._make_file_ir(assemblies={})  # no assemblies registered
        builder = _builder(file_ir)
        chorus_ir = self._make_chorus_ir()
        with self.assertRaises(EffectiveIRBuilderError) as ctx:
            builder.build_chorus_effective_ir(chorus_ir)
        self.assertIn("CoreAssembly", str(ctx.exception))

    def test_chorus_effective_ir_resolves_multiple_assemblies(self):
        from chord.ir.types import AssemblyRefIR, ChorusIR, AssemblyEffectiveIR
        assemblies_ir = {
            "CoreAssembly@1.0": self._make_assembly("CoreAssembly", "1.0"),
            "AuxAssembly@2.0": self._make_assembly("AuxAssembly", "2.0"),
        }
        file_ir = self._make_file_ir(assemblies=assemblies_ir)
        builder = _builder(file_ir)
        chorus_ir = ChorusIR(
            name="MultiChorus",
            version="1.0",
            assemblies={
                "core": AssemblyRefIR(alias="core", name="CoreAssembly", version="1.0"),
                "aux": AssemblyRefIR(alias="aux", name="AuxAssembly", version="2.0"),
            },
        )
        result = builder.build_chorus_effective_ir(chorus_ir)
        self.assertEqual(len(result.assemblies), 2)
        self.assertIsInstance(result.assemblies["core"], AssemblyEffectiveIR)
        self.assertIsInstance(result.assemblies["aux"], AssemblyEffectiveIR)
        self.assertEqual(result.assemblies["aux"].name, "AuxAssembly")


class TestBuildScenaEffectiveIR(unittest.TestCase):
    def test_builds_scena_effective_ir_with_typed_blocks(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            resources=ResourcesIR(
                categories={
                    "compute": ResourceCategoryIR(
                        name="compute",
                        entries={"cores": NumberIR(2), "memory_gb": NumberIR(8)},
                    )
                }
            ),
            providers=ProviderConfigIR(values={"primary": StringIR("openai")}),
            memory=MemoryConfigIR(values={"cache": StringIR("enabled")}),
            safety=SafetyConfigIR(values={"mode": StringIR("strict")}),
            ingress=IngressIR(
                entries={
                    "api": IngressEntryIR(
                        name="api",
                        fields={"port": NumberIR(443), "protocol": StringIR("https")},
                    )
                }
            ),
            allow=AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.*")]}),
            deny=DenyIR(patterns={"personas": ArtifactPatternIR(kind="personas", pattern="debug.*")}),
            registry=RegistryOverlayIR(entries={"overlay_path": StringIR("overlays/team-alpha")}),
            run=RunChorusIR(name="MainSuite", version="1.0"),
            uses=[DependencyIR("persona", "Researcher", "1.0", "researcher")],
            metadata=MetadataIR(values={"owner": StringIR("platform")}),
        )

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={"MainSuite@1.0": ChorusIR(name="MainSuite", version="1.0")},
            scenas={"HostContainer@1.0": scena_ir},
        )
        builder = _builder(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        result = builder.build_scena_effective_ir(scena_ir, registry)

        self.assertIsInstance(result, ScenaEffectiveIR)
        self.assertEqual((result.name, result.version), ("HostContainer", "1.0"))
        self.assertEqual(result.resources.categories["compute"].entries["cores"], NumberIR(2))
        self.assertEqual(result.providers.values["primary"], StringIR("openai"))
        self.assertEqual(result.memory.values["cache"], StringIR("enabled"))
        self.assertEqual(result.safety.values["mode"], StringIR("strict"))
        self.assertEqual(result.ingress.entries["api"].fields["port"], NumberIR(443))
        self.assertEqual(result.allow.patterns["personas"][0], ArtifactPatternIR(kind="personas", pattern="core.*"))
        self.assertEqual(result.deny.patterns["personas"], ArtifactPatternIR(kind="personas", pattern="debug.*"))
        self.assertEqual(result.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))
        self.assertEqual((result.run.name, result.run.version), ("MainSuite", "1.0"))
        self.assertEqual(result.uses[0], DependencyIR("persona", "Researcher", "1.0", "researcher"))
        self.assertEqual(result.metadata["owner"], StringIR("platform"))

    def test_build_scena_effective_ir_orders_categories_ingress_and_registry(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            resources=ResourcesIR(
                categories={
                    "custom.accel": ResourceCategoryIR(name="custom.accel", entries={"quota": NumberIR(2)}),
                    "tokens": ResourceCategoryIR(name="tokens", entries={"max": NumberIR(1000)}),
                    "compute": ResourceCategoryIR(name="compute", entries={"threads": NumberIR(8), "cores": NumberIR(2)}),
                }
            ),
            ingress=IngressIR(
                entries={
                    "zeta": IngressEntryIR(name="zeta", fields={"port": NumberIR(443)}),
                    "alpha": IngressEntryIR(name="alpha", fields={"port": NumberIR(80)}),
                }
            ),
            registry=RegistryOverlayIR(
                entries={
                    "z_path": StringIR("z"),
                    "a_path": StringIR("a"),
                }
            ),
            run=RunChorusIR(name="MainSuite", version="1.0"),
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={"MainSuite@1.0": ChorusIR(name="MainSuite", version="1.0")},
            scenas={"HostContainer@1.0": scena_ir},
        )
        builder = _builder(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        result = builder.build_scena_effective_ir(scena_ir, registry)

        self.assertEqual(list(result.resources.categories.keys()), ["compute", "tokens", "custom.accel"])
        self.assertEqual(list(result.resources.categories["compute"].entries.keys()), ["cores", "threads"])
        self.assertEqual(list(result.ingress.entries.keys()), ["alpha", "zeta"])
        self.assertEqual(list(result.registry.entries.keys()), ["a_path", "z_path"])

    def test_build_scena_effective_ir_raises_for_unknown_chorus_in_registry(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            run=RunChorusIR(name="MissingSuite", version="1.0"),
        )
        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={}, choruses={}, scenas={"HostContainer@1.0": scena_ir})
        builder = _builder(file_ir)
        registry = _ScenaRegistry(choruses={})

        with self.assertRaises(EffectiveIRBuilderError):
            builder.build_scena_effective_ir(scena_ir, registry)

    def test_build_scena_effective_ir_filters_artifact_graph(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            allow=AllowIR(
                patterns={
                    "personas": ArtifactPatternIR(kind="personas", pattern="Researcher@1.*"),
                    "clusters": ArtifactPatternIR(kind="clusters", pattern="CoreCluster@*"),
                    "assemblies": ArtifactPatternIR(kind="assemblies", pattern="CoreAssembly@1.*"),
                    "choruses": ArtifactPatternIR(kind="choruses", pattern="MainSuite@1.*"),
                }
            ),
            deny=DenyIR(
                patterns={
                    "personas": ArtifactPatternIR(kind="personas", pattern="Debug*@*"),
                }
            ),
            run=RunChorusIR(name="MainSuite", version="1.0"),
            uses=[DependencyIR("persona", "Researcher", "1.0", "researcher")],
        )
        core_assembly = _minimal_assembly()
        core_assembly.profile_refs = ["base@1.0"]
        file_ir = ChordFileIR(
            personas={
                "Researcher@1.0": PersonaIR(profile_refs=["chorais@1.0"], name="Researcher", version="1.0", cognition={}, config={}),
                "Debugger@1.0": PersonaIR(profile_refs=["chorais@1.0"], name="Debugger", version="1.0", cognition={}, config={}),
            },
            clusters={
                "CoreCluster@1.0": ClusterIR(
                    name="CoreCluster",
                    version="1.0",
                    cognition={},
                    config={},
                    profile_refs=["base@1.0"],
                ),
            },
            assemblies={
                "CoreAssembly@1.0": core_assembly,
            },
            choruses={
                "MainSuite@1.0": ChorusIR(
                    name="MainSuite",
                    version="1.0",
                    profile_refs=["base@1.0"],
                    assemblies={
                        "core": AssemblyRefIR(alias="core", name="CoreAssembly", version="1.0"),
                    },
                ),
                "DebugSuite@1.0": ChorusIR(name="DebugSuite", version="1.0", profile_refs=["base@1.0"]),
            },
            scenas={"HostContainer@1.0": scena_ir},
        )

        result = _builder(file_ir).build_scena_effective_ir(
            scena_ir,
            _ScenaRegistry(choruses=file_ir.choruses),
        )

        self.assertEqual(result.artifact_graph.personas, ["Researcher@1.0"])
        self.assertEqual(result.artifact_graph.clusters, ["CoreCluster@1.0"])
        self.assertEqual(result.artifact_graph.assemblies, ["CoreAssembly@1.0"])
        self.assertEqual(result.artifact_graph.choruses, ["MainSuite@1.0"])

    def test_build_scena_effective_ir_raises_filter_conflict(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            profile_refs=["base@1.0"],
            allow=AllowIR(patterns={"choruses": ArtifactPatternIR(kind="choruses", pattern="MainSuite@1.0")}),
            deny=DenyIR(patterns={"choruses": ArtifactPatternIR(kind="choruses", pattern="MainSuite@1.0")}),
            run=RunChorusIR(name="MainSuite", version="1.0"),
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={"MainSuite@1.0": ChorusIR(name="MainSuite", version="1.0", profile_refs=["base@1.0"])},
            scenas={"HostContainer@1.0": scena_ir},
        )

        with self.assertRaises(ScenaArtifactFilterConflictError):
            _builder(file_ir).build_scena_effective_ir(
                scena_ir,
                _ScenaRegistry(choruses=file_ir.choruses),
            )

    def test_build_scena_effective_ir_raises_for_missing_run_assembly(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            profile_refs=["base@1.0"],
            run=RunChorusIR(name="MainSuite", version="1.0"),
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={
                "MainSuite@1.0": ChorusIR(
                    name="MainSuite",
                    version="1.0",
                    profile_refs=["base@1.0"],
                    assemblies={
                        "core": AssemblyRefIR(alias="core", name="MissingAssembly", version="1.0"),
                    },
                )
            },
            scenas={"HostContainer@1.0": scena_ir},
        )

        with self.assertRaises(EffectiveIRBuilderError):
            _builder(file_ir).build_scena_effective_ir(
                scena_ir,
                _ScenaRegistry(choruses=file_ir.choruses),
            )

    def test_build_scena_effective_ir_raises_for_denied_run_assembly(self):
        scena_ir = ScenaIR(
            name="HostContainer",
            version="1.0",
            profile_refs=["base@1.0"],
            deny=DenyIR(
                patterns={
                    "assemblies": ArtifactPatternIR(kind="assemblies", pattern="CoreAssembly@1.*"),
                }
            ),
            run=RunChorusIR(name="MainSuite", version="1.0"),
        )
        core_assembly = _minimal_assembly()
        core_assembly.profile_refs = ["base@1.0"]
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={
                "CoreAssembly@1.0": core_assembly,
            },
            choruses={
                "MainSuite@1.0": ChorusIR(
                    name="MainSuite",
                    version="1.0",
                    profile_refs=["base@1.0"],
                    assemblies={
                        "core": AssemblyRefIR(alias="core", name="CoreAssembly", version="1.0"),
                    },
                ),
            },
            scenas={"HostContainer@1.0": scena_ir},
        )

        with self.assertRaises(ScenaArtifactDeniedError):
            _builder(file_ir).build_scena_effective_ir(
                scena_ir,
                _ScenaRegistry(choruses=file_ir.choruses),
            )


if __name__ == "__main__":
    unittest.main()
