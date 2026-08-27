"""
Unit tests for IRBuilder.convert_value and related functionality.
Tests basic ValueIR conversion from AST values.
"""

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    AssemblyRefIR,
    BooleanIR,
    ChorusIR,
    DependencyIR,
    DenyIR,
    ExecutionFlagsIR,
    HeredocIR,
    IngressEntryIR,
    IngressIR,
    InterpolatedStringIR,
    InterpolationIR,
    FilterCallIR,
    ListIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NullIR,
    NumberIR,
    ProviderConfigIR,
    ReferenceIR,
    ResourceCategoryIR,
    RegistryOverlayIR,
    ResourcesIR,
    RunChorusIR,
    RoutingIR,
    SafetyConfigIR,
    ScenaIR,
    StringIR,
)
from chord.ir.validator import ChorusIRValidationError, IRValidator
from chord.parser.ast import parse_chord_text


class TestConvertValue(unittest.TestCase):
    """Test basic value conversion."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_convert_null(self):
        """Test None → NullIR."""
        result = self.builder.convert_value(None)
        self.assertIsInstance(result, NullIR)

    def test_convert_boolean_true(self):
        """Test True → BooleanIR."""
        result = self.builder.convert_value(True)
        self.assertIsInstance(result, BooleanIR)
        self.assertTrue(result.value)

    def test_convert_boolean_false(self):
        """Test False → BooleanIR."""
        result = self.builder.convert_value(False)
        self.assertIsInstance(result, BooleanIR)
        self.assertFalse(result.value)

    def test_convert_int(self):
        """Test int → NumberIR."""
        result = self.builder.convert_value(42)
        self.assertIsInstance(result, NumberIR)
        self.assertEqual(result.value, 42)

    def test_convert_float(self):
        """Test float → NumberIR."""
        result = self.builder.convert_value(3.14)
        self.assertIsInstance(result, NumberIR)
        self.assertAlmostEqual(result.value, 3.14)

    def test_convert_plain_string(self):
        """Test plain string → StringIR."""
        result = self.builder.convert_value("hello world")
        self.assertIsInstance(result, StringIR)
        self.assertEqual(result.value, "hello world")

    def test_convert_interpolated_string_simple(self):
        """Test interpolated string with ${ref} → InterpolatedStringIR."""
        result = self.builder.convert_value("Hello ${name}!")
        self.assertIsInstance(result, InterpolatedStringIR)
        self.assertEqual(len(result.parts), 3)
        
        # First part: literal
        self.assertIsInstance(result.parts[0], str)
        self.assertEqual(result.parts[0], "Hello ")
        
        # Second part: interpolation
        self.assertIsInstance(result.parts[1], InterpolationIR)
        self.assertEqual(result.parts[1].reference.path, ["name"])
        self.assertIsNone(result.parts[1].format)
        self.assertEqual(result.parts[1].filters, [])
        
        # Third part: literal
        self.assertIsInstance(result.parts[2], str)
        self.assertEqual(result.parts[2], "!")

    def test_convert_interpolated_string_with_format(self):
        """Test interpolation with format specifier ${ref:format} → InterpolatedStringIR."""
        result = self.builder.convert_value("Data: ${data:json}")
        self.assertIsInstance(result, InterpolatedStringIR)
        
        # Find the interpolation
        interp = next((p for p in result.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["data"])
        self.assertEqual(interp.format, "json")
        self.assertEqual(interp.filters, [])

    def test_convert_interpolated_string_curly_braces(self):
        """Test interpolation with {{ref}} syntax → InterpolatedStringIR."""
        result = self.builder.convert_value("Value: {{x}}")
        self.assertIsInstance(result, InterpolatedStringIR)
        
        # Find the interpolation
        interp = next((p for p in result.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["x"])
        self.assertIsNone(interp.format)
        self.assertEqual(interp.filters, [])

    def test_interpolation_ir_supports_first_class_filter_calls(self):
        interp = InterpolationIR(
            reference=ReferenceIR(path=["node", "output"]),
            filters=[
                FilterCallIR(name="lower", args=[]),
                FilterCallIR(name="replace", args=[StringIR("a"), StringIR("b")]),
            ],
        )

        self.assertEqual(len(interp.filters), 2)
        self.assertEqual(interp.filters[0].name, "lower")
        self.assertEqual([arg.value for arg in interp.filters[1].args], ["a", "b"])

    def test_convert_interpolated_string_with_filter_builds_filter_calls(self):
        result = self.builder.convert_value("Data: ${node.output | lower}")
        self.assertIsInstance(result, InterpolatedStringIR)

        interp = next((p for p in result.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertIsNone(interp.format)
        self.assertEqual(len(interp.filters), 1)
        self.assertEqual(interp.filters[0].name, "lower")
        self.assertEqual(interp.filters[0].args, [])

    def test_convert_interpolated_string_with_chained_filters_and_args(self):
        result = self.builder.convert_value(
            'Data: ${node.output | replace("a","b") | upper}'
        )
        self.assertIsInstance(result, InterpolatedStringIR)

        interp = next((p for p in result.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertIsNone(interp.format)
        self.assertEqual(len(interp.filters), 2)
        self.assertEqual(interp.filters[0].name, "replace")
        self.assertEqual([arg.value for arg in interp.filters[0].args], ["a", "b"])
        self.assertEqual(interp.filters[1].name, "upper")
        self.assertEqual(interp.filters[1].args, [])

    def test_convert_interpolated_string_pipe_parsing_does_not_break_legacy_format(self):
        result = self.builder.convert_value("Data: ${node.output:json}")
        self.assertIsInstance(result, InterpolatedStringIR)

        interp = next((p for p in result.parts if isinstance(p, InterpolationIR)), None)
        self.assertIsNotNone(interp)
        self.assertEqual(interp.reference.path, ["node", "output"])
        self.assertEqual(interp.format, "json")
        self.assertEqual(interp.filters, [])

    def test_convert_list(self):
        """Test list → ListIR."""
        result = self.builder.convert_value([1, "text", True, None])
        self.assertIsInstance(result, ListIR)
        self.assertEqual(len(result.items), 4)
        
        self.assertIsInstance(result.items[0], NumberIR)
        self.assertIsInstance(result.items[1], StringIR)
        self.assertIsInstance(result.items[2], BooleanIR)
        self.assertIsInstance(result.items[3], NullIR)

    def test_convert_map(self):
        """Test dict → MapIR."""
        result = self.builder.convert_value({"key1": "value1", "key2": 42})
        self.assertIsInstance(result, MapIR)
        self.assertEqual(len(result.entries), 2)
        
        self.assertIsInstance(result.entries["key1"], StringIR)
        self.assertIsInstance(result.entries["key2"], NumberIR)

    def test_convert_map_arrow_form(self):
        """Test map with arrow form → normalized to StringIR value."""
        ast_map = {"target": "-> endpoint"}
        result = self.builder.convert_value(ast_map)
        self.assertIsInstance(result, MapIR)
        self.assertIsInstance(result.entries["target"], StringIR)
        self.assertEqual(result.entries["target"].value, "endpoint")

    def test_convert_nested_structures(self):
        """Test nested list and map."""
        ast = {
            "items": [1, 2, {"nested": "value"}],
            "metadata": {"count": 3}
        }
        result = self.builder.convert_value(ast)
        self.assertIsInstance(result, MapIR)
        
        items = result.entries["items"]
        self.assertIsInstance(items, ListIR)
        self.assertEqual(len(items.items), 3)

    def test_convert_structured_heredoc(self):
        """Test structured heredoc dict -> HeredocIR preserving fields and interpolations."""
        ast_heredoc = {
            'type': 'heredoc',
            'tag': None,
            'raw': False,
            'terminator': 'EOF',
            'content': 'Hello ${user.name}',
            'interpolations': [
                {'type': 'reference', 'path': ['user', 'name']},
            ],
        }

        result = self.builder.convert_heredoc(ast_heredoc)
        self.assertIsInstance(result, HeredocIR)
        self.assertEqual(result.tag, None)
        self.assertEqual(result.raw, False)
        self.assertEqual(result.terminator, 'EOF')
        self.assertEqual(result.content, 'Hello ${user.name}')
        self.assertIsNotNone(result.interpolations)
        self.assertEqual(len(result.interpolations), 1)
        self.assertEqual(result.interpolations[0].path, ['user', 'name'])


class TestReferenceExtraction(unittest.TestCase):
    """Test reference parsing."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_parse_simple_reference(self):
        """Test parsing simple reference."""
        ref = self.builder._parse_reference("foo")
        self.assertIsInstance(ref, ReferenceIR)
        self.assertEqual(ref.path, ["foo"])

    def test_parse_dotted_reference(self):
        """Test parsing dotted reference."""
        ref = self.builder._parse_reference("foo.bar.baz")
        self.assertIsInstance(ref, ReferenceIR)
        self.assertEqual(ref.path, ["foo", "bar", "baz"])

    def test_parse_reference_with_spaces(self):
        """Test parsing reference with spaces."""
        ref = self.builder._parse_reference("foo . bar . baz")
        self.assertIsInstance(ref, ReferenceIR)
        self.assertEqual(ref.path, ["foo", "bar", "baz"])


class TestInterpolationDetection(unittest.TestCase):
    """Test interpolation detection."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_detect_dollar_curly_braces(self):
        """Test detection of ${ref} syntax."""
        self.assertTrue(self.builder._is_interpolated_string("Hello ${name}"))

    def test_detect_curly_braces(self):
        """Test detection of {{ref}} syntax."""
        self.assertTrue(self.builder._is_interpolated_string("Value: {{x}}"))


class TestExpansionIRBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_file_ir_collects_expansion(self):
        text = """
expansion > general TextTools@1.0 {
    description: "helpers"
    uses {
        general BaseTools@1.0 as base
    }
}
"""
        ast = parse_chord_text(text)
        file_ir = IRBuilder().build_file_ir(ast)

        key = "general:TextTools@1.0"
        self.assertIn(key, file_ir.expansions)
        expansion = file_ir.expansions[key]
        self.assertEqual(expansion.category, "general")
        self.assertEqual(expansion.name, "TextTools")
        self.assertEqual(expansion.version, "1.0")
        self.assertEqual(len(expansion.uses), 1)
        self.assertEqual(expansion.uses[0].category, "general")
        self.assertEqual(expansion.uses[0].name, "BaseTools")

    def test_build_expansion_ir_rejects_unknown_category(self):
        builder = IRBuilder()
        ast_expansion = {
            "type": "expansion",
            "category": "unknown",
            "name": {"name": "TextTools", "version": "1.0"},
            "body": [],
        }

        with self.assertRaises(ValueError):
            builder.build_expansion_ir(ast_expansion)

    def test_no_interpolation(self):
        """Test string without interpolation."""
        self.assertFalse(self.builder._is_interpolated_string("plain string"))

    def test_no_interpolation_with_braces(self):
        """Test string with braces but not interpolation syntax."""
        self.assertFalse(self.builder._is_interpolated_string("{not} an {interpolation}"))


class TestChorusIRBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_chorus_ir_minimal(self):
        ast = {
            "type": "chorus",
            "name": {"name": "MyChorus", "version": "1.0"},
            "body": [
                {"assemblies": [{"as": "primary", "name": {"name": "CoreAssembly", "version": "2.0"}}]},
            ],
        }
        chorus_ir = self.builder.build_chorus_ir(ast)
        self.assertIsInstance(chorus_ir, ChorusIR)
        self.assertEqual(chorus_ir.name, "MyChorus")
        self.assertEqual(chorus_ir.version, "1.0")
        self.assertIn("primary", chorus_ir.assemblies)
        ref = chorus_ir.assemblies["primary"]
        self.assertIsInstance(ref, AssemblyRefIR)
        self.assertEqual(ref.alias, "primary")
        self.assertEqual(ref.name, "CoreAssembly")
        self.assertEqual(ref.version, "2.0")
        self.assertIsNone(chorus_ir.routing)
        self.assertIsNone(chorus_ir.providers)
        self.assertIsNone(chorus_ir.memory)
        self.assertIsNone(chorus_ir.safety)
        self.assertIsNone(chorus_ir.execution)
        self.assertEqual(chorus_ir.uses, [])
        self.assertIsNone(chorus_ir.metadata)

    def test_build_chorus_ir_full(self):
        ast = {
            "type": "chorus",
            "name": {"name": "FullChorus", "version": "3.0"},
            "body": [
                {"assemblies": [
                    {"as": "alpha", "name": {"name": "AlphaAssembly", "version": "1.0"}},
                    {"as": "beta", "name": {"name": "BetaAssembly", "version": "2.0"}},
                ]},
                {"routing": {"default": "alpha"}},
                {"providers": {"llm": "openai"}},
                {"memory": {"enabled": True}},
                {"safety": {"guardrails": "strict"}},
                {"execution": {"timeout": 30}},
                {"uses": [
                    {"type": "assembly", "name": {"name": "HelperAssembly", "version": "1.0"}, "as": "helper"},
                ]},
                {"metadata": {"owner": "team-ai"}},
            ],
        }
        chorus_ir = self.builder.build_chorus_ir(ast)
        self.assertEqual(chorus_ir.name, "FullChorus")
        self.assertEqual(chorus_ir.version, "3.0")
        self.assertEqual(len(chorus_ir.assemblies), 2)
        self.assertIn("alpha", chorus_ir.assemblies)
        self.assertIn("beta", chorus_ir.assemblies)
        self.assertIsInstance(chorus_ir.routing, RoutingIR)
        self.assertIn("default", chorus_ir.routing.values)
        self.assertIsInstance(chorus_ir.providers, ProviderConfigIR)
        self.assertIsInstance(chorus_ir.memory, MemoryConfigIR)
        self.assertIsInstance(chorus_ir.safety, SafetyConfigIR)
        self.assertIsInstance(chorus_ir.execution, ExecutionFlagsIR)
        self.assertEqual(len(chorus_ir.uses), 1)
        dep = chorus_ir.uses[0]
        self.assertIsInstance(dep, DependencyIR)
        self.assertEqual(dep.dependency_type, "assembly")
        self.assertEqual(dep.name, "HelperAssembly")
        self.assertEqual(dep.alias, "helper")
        self.assertIsInstance(chorus_ir.metadata, MetadataIR)

    def test_build_chorus_ir_rejects_wrong_type(self):
        with self.assertRaises(ValueError):
            self.builder.build_chorus_ir({"type": "assembly", "name": {"name": "X", "version": "1.0"}, "body": []})

    def test_build_chorus_ir_rejects_missing_name(self):
        with self.assertRaises(ValueError):
            self.builder.build_chorus_ir({"type": "chorus", "name": {}, "body": []})

    def test_build_file_ir_collects_chorus(self):
        text = """
chorus > MyChorus@1.0 {
    assemblies {
        primary CoreAssembly@2.0
    }
}
"""
        ast = parse_chord_text(text)
        file_ir = self.builder.build_file_ir(ast)
        self.assertIn("MyChorus@1.0", file_ir.choruses)
        chorus_ir = file_ir.choruses["MyChorus@1.0"]
        self.assertEqual(chorus_ir.name, "MyChorus")
        self.assertEqual(chorus_ir.version, "1.0")
        self.assertIn("primary", chorus_ir.assemblies)
        self.assertEqual(chorus_ir.assemblies["primary"].name, "CoreAssembly")


class TestChorusIRValidator(unittest.TestCase):
    def setUp(self):
        self.validator = IRValidator()

    def _make_chorus(self, assemblies=None, routing=None):
        if assemblies is None:
            assemblies = {"main": AssemblyRefIR(alias="main", name="X", version="1.0")}
        return ChorusIR(
            name="TestChorus",
            version="1.0",
            assemblies=assemblies,
            routing=routing,
        )

    def test_validate_chorus_passes_valid(self):
        chorus_ir = self._make_chorus()
        self.validator.validate_chorus(chorus_ir)  # no exception

    def test_validate_chorus_fails_empty_assemblies(self):
        chorus_ir = self._make_chorus(assemblies={})
        with self.assertRaises(ChorusIRValidationError) as ctx:
            self.validator.validate_chorus(chorus_ir)
        codes = {i.code for i in ctx.exception.issues}
        self.assertIn("chorus.assemblies.empty", codes)

    def test_validate_chorus_fails_blank_name(self):
        chorus_ir = ChorusIR(
            name="",
            version="1.0",
            assemblies={"main": AssemblyRefIR(alias="main", name="X", version="1.0")},
        )
        with self.assertRaises(ChorusIRValidationError) as ctx:
            self.validator.validate_chorus(chorus_ir)
        codes = {i.code for i in ctx.exception.issues}
        self.assertIn("chorus.name.invalid", codes)

    def test_validate_chorus_fails_duplicate_assembly_target(self):
        assemblies = {
            "alias1": AssemblyRefIR(alias="alias1", name="SameAssembly", version="1.0"),
            "alias2": AssemblyRefIR(alias="alias2", name="SameAssembly", version="1.0"),
        }
        chorus_ir = self._make_chorus(assemblies=assemblies)
        with self.assertRaises(ChorusIRValidationError) as ctx:
            self.validator.validate_chorus(chorus_ir)
        codes = {i.code for i in ctx.exception.issues}
        self.assertIn("chorus.assemblies.duplicate_target", codes)


class TestScenaIRBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_scena_ir_full(self):
        ast = {
            "type": "scena",
            "name": {"name": "HostContainer", "version": "1.0"},
            "body": [
                {"resources": {"compute": {"cores": 2}, "memory": {"limit": "8GB"}}},
                {"providers": {"llm": {"vendor": "openai"}}},
                {"memory": {"backend": {"kind": "redis"}}},
                {"safety": {"policy": {"mode": "strict"}}},
                {"ingress": {"api": {"port": 443}}},
                {"allow": {"personas": ["^persona\\..*", "^chorus\\..*"]}},
                {"deny": {"personas": ["^secret\\..*"]}},
                {"registry": {"overlay_path": "overlays/team-alpha"}},
                {"run": {"chorus": "MainSuite@1.0"}},
                {
                    "uses": [
                        {
                            "type": "persona",
                            "name": {"name": "Researcher", "version": "1.0"},
                            "as": "researcher",
                        }
                    ]
                },
                {"metadata": {"owner": "platform"}},
            ],
        }

        scena_ir = self.builder.build_scena_ir(ast)
        self.assertIsInstance(scena_ir, ScenaIR)
        self.assertEqual(scena_ir.name, "HostContainer")
        self.assertEqual(scena_ir.version, "1.0")
        self.assertIsInstance(scena_ir.resources, ResourcesIR)
        self.assertIsInstance(scena_ir.resources.categories["compute"], ResourceCategoryIR)
        self.assertEqual(scena_ir.resources.categories["compute"].entries["cores"], NumberIR(2))
        self.assertIsInstance(scena_ir.providers, ProviderConfigIR)
        self.assertIsInstance(scena_ir.memory, MemoryConfigIR)
        self.assertIsInstance(scena_ir.safety, SafetyConfigIR)
        self.assertIsInstance(scena_ir.ingress, IngressIR)
        self.assertIsInstance(scena_ir.ingress.entries["api"], IngressEntryIR)
        self.assertEqual(scena_ir.ingress.entries["api"].fields["port"], NumberIR(443))
        self.assertIsInstance(scena_ir.allow, AllowIR)
        self.assertIsInstance(scena_ir.allow.patterns["personas"][0], ArtifactPatternIR)
        self.assertIsInstance(scena_ir.deny, DenyIR)
        self.assertIsInstance(scena_ir.registry, RegistryOverlayIR)
        self.assertEqual(scena_ir.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))
        self.assertIsInstance(scena_ir.run, RunChorusIR)
        self.assertEqual((scena_ir.run.name, scena_ir.run.version), ("MainSuite", "1.0"))
        self.assertIsInstance(scena_ir.metadata, MetadataIR)
        self.assertEqual(len(scena_ir.uses), 1)
        self.assertEqual(scena_ir.uses[0], DependencyIR("persona", "Researcher", "1.0", "researcher"))

    def test_build_file_ir_collects_scena(self):
        text = """
chorus > MainSuite@1.0 {
    assemblies { main Main@1.0 }
}

assembly Main@1.0 {
    description: \"main\"
}

scena > HostContainer@1.0 {
        resources {
            compute {
                cores: 2
            }
        }
        run {
            chorus: MainSuite@1.0
        }
}
"""
        ast = parse_chord_text(text)
        file_ir = self.builder.build_file_ir(ast)
        self.assertIn("HostContainer@1.0", file_ir.scenas)
        scena_ir = file_ir.scenas["HostContainer@1.0"]
        self.assertEqual(scena_ir.name, "HostContainer")
        self.assertEqual((scena_ir.run.name, scena_ir.run.version), ("MainSuite", "1.0"))


if __name__ == "__main__":
    unittest.main()
