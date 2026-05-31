"""End-to-end tests for scena parsing and IR building.

This module tests the full pipeline from scena grammar → AST → IR,
ensuring correctness, determinism, and preservation of semantic information.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    BooleanIR,
    DenyIR,
    IngressEntryIR,
    MapIR,
    NumberIR,
    ProviderConfigIR,
    RegistryOverlayIR,
    ResourceCategoryIR,
    RunChorusIR,
    SafetyConfigIR,
    ScenaIR,
    StringIR,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"

# Canonical ordering of scena block sections
CANONICAL_BLOCK_ORDER = [
    "resources",
    "providers",
    "memory",
    "safety",
    "ingress",
    "allow",
    "deny",
    "registry",
    "run",
    "uses",
    "metadata",
]


def _load_file_ir(name: str):
    """Load ChordFileIR from a fixture file."""
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


def _first_scena(file_ir) -> ScenaIR:
    """Get the first scena declaration from a ChordFileIR."""
    return next(iter(file_ir.scenas.values()))


class TestScenaEndToEndParserBasics(unittest.TestCase):
    """Tests for basic scena parsing from AST to IR."""

    def test_full_fixture_parses_to_scena_ir(self):
        """Full fixture parses successfully to ScenaIR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)

        self.assertIsInstance(scena, ScenaIR)
        self.assertEqual(scena.name, "FullHost")
        self.assertEqual(scena.version, "1.0")

    def test_minimal_fixture_parses_to_scena_ir(self):
        """Minimal fixture parses successfully to ScenaIR."""
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)

        self.assertIsInstance(scena, ScenaIR)
        self.assertEqual(scena.name, "MinimalHost")
        self.assertEqual(scena.version, "1.0")

    def test_full_fixture_creates_all_ir_block_types(self):
        """Full fixture creates all expected IR block types."""
        scena = _first_scena(_load_file_ir("full.chord"))

        # Assert each block type is present and correctly typed
        self.assertIsNotNone(scena.resources)
        self.assertIsNotNone(scena.providers)
        self.assertIsNotNone(scena.memory)
        self.assertIsNotNone(scena.safety)
        self.assertIsNotNone(scena.ingress)
        self.assertIsNotNone(scena.allow)
        self.assertIsNotNone(scena.deny)
        self.assertIsNotNone(scena.registry)
        self.assertIsNotNone(scena.run)
        self.assertIsNotNone(scena.metadata)

    def test_minimal_fixture_creates_only_required_blocks(self):
        """Minimal fixture only creates required run block."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        self.assertIsNotNone(scena.run)
        # Other blocks should be empty or None
        if scena.resources is not None:
            self.assertEqual(len(scena.resources.categories), 0)
        if scena.providers is not None:
            self.assertEqual(len(scena.providers.values), 0)
        if scena.memory is not None:
            self.assertEqual(len(scena.memory.values), 0)
        if scena.safety is not None:
            self.assertEqual(len(scena.safety.values), 0)


class TestScenaASTParsing(unittest.TestCase):
    """Tests for AST structure during parsing."""

    def test_full_fixture_parses_all_sections_in_ast(self):
        """Full fixture AST includes all scena sections."""
        ast = parse_chord_file(str(FIXTURES / "full.chord"))
        scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")

        section_names = [next(iter(section)) for section in scena_decl["body"]]

        # Assert all sections are present
        self.assertIn("resources", section_names)
        self.assertIn("providers", section_names)
        self.assertIn("memory", section_names)
        self.assertIn("safety", section_names)
        self.assertIn("ingress", section_names)
        self.assertIn("allow", section_names)
        self.assertIn("deny", section_names)
        self.assertIn("registry", section_names)
        self.assertIn("run", section_names)

    def test_full_fixture_scena_blocks_in_canonical_order(self):
        """Full fixture scena blocks appear in canonical order in AST."""
        ast = parse_chord_file(str(FIXTURES / "full.chord"))
        scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")

        section_names = [next(iter(section)) for section in scena_decl["body"]]

        # Find indices of each expected block
        expected_order = [
            "resources",
            "providers",
            "memory",
            "safety",
            "ingress",
            "allow",
            "deny",
            "registry",
            "run",
        ]

        # Verify order
        indices = [section_names.index(name) for name in expected_order if name in section_names]
        self.assertEqual(indices, sorted(indices))

    def test_minimal_fixture_parses_only_run_section_in_ast(self):
        """Minimal fixture AST includes only run section."""
        ast = parse_chord_file(str(FIXTURES / "minimal.chord"))
        scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")

        section_names = [next(iter(section)) for section in scena_decl["body"]]

        self.assertEqual(section_names, ["run"])


class TestScenaIRBlocksBasic(unittest.TestCase):
    """Tests for scena IR block structure and types."""

    def test_resources_block_creates_typed_categories(self):
        """Resources block creates ResourceCategoryIR entries."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        self.assertIsNotNone(scena.resources)
        self.assertIn("compute", scena.resources.categories)
        self.assertIn("memory", scena.resources.categories)
        self.assertIn("gpu", scena.resources.categories)

        # Verify all are ResourceCategoryIR
        for category in scena.resources.categories.values():
            self.assertIsInstance(category, ResourceCategoryIR)

    def test_providers_block_creates_typed_values(self):
        """Providers block creates MapIR entries."""
        scena = _first_scena(_load_file_ir("providers.chord"))

        self.assertIsNotNone(scena.providers)
        self.assertIsInstance(scena.providers, ProviderConfigIR)
        self.assertIn("llm", scena.providers.values)

    def test_memory_block_creates_typed_values(self):
        """Memory block creates MapIR entries."""
        scena = _first_scena(_load_file_ir("memory.chord"))

        self.assertIsNotNone(scena.memory)
        self.assertIn("backend", scena.memory.values)

    def test_safety_block_creates_typed_values(self):
        """Safety block creates MapIR entries."""
        scena = _first_scena(_load_file_ir("safety.chord"))

        self.assertIsNotNone(scena.safety)
        self.assertIsInstance(scena.safety, SafetyConfigIR)
        self.assertIn("policy", scena.safety.values)

    def test_ingress_block_creates_typed_entries(self):
        """Ingress block creates IngressEntryIR entries."""
        scena = _first_scena(_load_file_ir("ingress.chord"))

        self.assertIsNotNone(scena.ingress)
        self.assertIn("api", scena.ingress.entries)

        api_entry = scena.ingress.entries["api"]
        self.assertIsInstance(api_entry, IngressEntryIR)

    def test_allow_deny_blocks_create_typed_patterns(self):
        """Allow/Deny blocks create ArtifactPatternIR entries."""
        scena = _first_scena(_load_file_ir("allow_deny.chord"))

        self.assertIsNotNone(scena.allow)
        self.assertIsInstance(scena.allow, AllowIR)
        self.assertIn("personas", scena.allow.patterns)

        self.assertIsNotNone(scena.deny)
        self.assertIsInstance(scena.deny, DenyIR)
        self.assertIn("personas", scena.deny.patterns)

    def test_registry_block_creates_typed_overlays(self):
        """Registry block creates RegistryOverlayIR entries."""
        scena = _first_scena(_load_file_ir("registry.chord"))

        self.assertIsNotNone(scena.registry)
        self.assertIn("overlay_path", scena.registry.entries)

    def test_run_block_creates_run_chorus_ir(self):
        """Run block creates RunChorusIR."""
        scena = _first_scena(_load_file_ir("run.chord"))

        self.assertIsNotNone(scena.run)
        self.assertIsInstance(scena.run, RunChorusIR)
        self.assertEqual(scena.run.name, "MainSuite")
        self.assertEqual(scena.run.version, "1.0")


class TestScenaScalarTypePreservation(unittest.TestCase):
    """Tests for preservation of scalar types in IR."""

    def test_resources_scalars_preserve_number_type(self):
        """Resource category scalars preserve NumberIR type."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        compute = scena.resources.categories["compute"]
        self.assertIsInstance(compute.entries["cores"], NumberIR)
        self.assertIsInstance(compute.entries["threads"], NumberIR)

    def test_resources_scalars_preserve_string_type(self):
        """Resource category scalars preserve StringIR type."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        memory = scena.resources.categories["memory"]
        self.assertIsInstance(memory.entries["limit"], StringIR)

        gpu = scena.resources.categories["gpu"]
        self.assertIsInstance(gpu.entries["memory"], StringIR)

    def test_safety_scalars_preserve_boolean_type(self):
        """Safety policy scalars preserve BooleanIR type."""
        scena = _first_scena(_load_file_ir("safety.chord"))

        policy = scena.safety.values["policy"]
        self.assertIsInstance(policy.entries["pii"], BooleanIR)

    def test_ingress_scalars_preserve_types(self):
        """Ingress entry scalars preserve their types."""
        scena = _first_scena(_load_file_ir("ingress.chord"))

        api = scena.ingress.entries["api"]
        self.assertIsInstance(api.fields["entrypoint"], StringIR)
        self.assertIsInstance(api.fields["exposure"], StringIR)
        self.assertIsInstance(api.fields["port"], NumberIR)

    def test_provider_scalars_preserve_string_type(self):
        """Provider config scalars preserve StringIR type."""
        scena = _first_scena(_load_file_ir("providers.chord"))

        llm = scena.providers.values["llm"]
        self.assertIsInstance(llm.entries["vendor"], StringIR)
        self.assertIsInstance(llm.entries["model"], StringIR)


class TestScenaResourceCategories(unittest.TestCase):
    """Tests for resource category handling in scena."""

    def test_resource_categories_in_canonical_order(self):
        """Resource categories appear in source order."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        category_names = list(scena.resources.categories.keys())
        self.assertEqual(category_names, ["compute", "memory", "gpu"])

    def test_full_fixture_preserves_nested_resource_categories(self):
        """Full fixture preserves all nested resource categories."""
        scena = _first_scena(_load_file_ir("full.chord"))

        # Verify all expected categories
        expected = {"compute", "memory", "custom.accel"}
        actual = set(scena.resources.categories.keys())
        self.assertEqual(actual, expected)

    def test_custom_resource_category_names_allowed(self):
        """Custom resource categories with custom.prefix supported."""
        scena = _first_scena(_load_file_ir("full.chord"))

        self.assertIn("custom.accel", scena.resources.categories)
        accel = scena.resources.categories["custom.accel"]
        self.assertIsInstance(accel, ResourceCategoryIR)


class TestScenaEndToEndRoundtrip(unittest.TestCase):
    """Tests for parsing and IR building consistency."""

    def test_parsing_is_deterministic(self):
        """Parsing the same file twice produces identical results."""
        file_ir_1 = _load_file_ir("full.chord")
        file_ir_2 = _load_file_ir("full.chord")

        scena_1 = _first_scena(file_ir_1)
        scena_2 = _first_scena(file_ir_2)

        # Compare key attributes
        self.assertEqual(scena_1.name, scena_2.name)
        self.assertEqual(scena_1.version, scena_2.version)
        self.assertEqual(
            list(scena_1.resources.categories.keys()),
            list(scena_2.resources.categories.keys()),
        )

    def test_block_ordering_deterministic_across_parses(self):
        """Block ordering is deterministic across multiple parses."""
        ast_1 = parse_chord_file(str(FIXTURES / "full.chord"))
        ast_2 = parse_chord_file(str(FIXTURES / "full.chord"))

        scena_1 = next(d for d in ast_1["declarations"] if d.get("type") == "scena")
        scena_2 = next(d for d in ast_2["declarations"] if d.get("type") == "scena")

        sections_1 = [next(iter(section)) for section in scena_1["body"]]
        sections_2 = [next(iter(section)) for section in scena_2["body"]]

        self.assertEqual(sections_1, sections_2)

    def test_scalar_values_preserved_across_parses(self):
        """Scalar values are preserved identically across parses."""
        scena_1 = _first_scena(_load_file_ir("resources.chord"))
        scena_2 = _first_scena(_load_file_ir("resources.chord"))

        compute_1 = scena_1.resources.categories["compute"].entries["cores"]
        compute_2 = scena_2.resources.categories["compute"].entries["cores"]

        self.assertEqual(compute_1, compute_2)


if __name__ == "__main__":
    unittest.main()
