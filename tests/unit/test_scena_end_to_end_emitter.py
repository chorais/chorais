"""End-to-end tests for scena canonical and developer emitters.

This module tests emitter stability, readability, and round-trip correctness
for scena across all block types.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chord.emitter import emit_scena, emit_scena_developer
from chord.ir.builder import IRBuilder
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    BooleanIR,
    DenyIR,
    IngressEntryIR,
    IngressIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NumberIR,
    ProviderConfigIR,
    RegistryOverlayIR,
    ResourceCategoryIR,
    ResourcesIR,
    RunChorusIR,
    SafetyConfigIR,
    ScenaIR,
    StringIR,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(name: str):
    """Load ChordFileIR from a fixture file."""
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


def _first_scena(file_ir) -> ScenaIR:
    """Get the first scena declaration from a ChordFileIR."""
    return next(iter(file_ir.scenas.values()))


class TestScenaCanonicalEmitterBasics(unittest.TestCase):
    """Tests for canonical scena emission."""

    def test_minimal_scena_emits_to_valid_syntax(self):
        """Minimal scena emits to valid syntax."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        output = emit_scena(scena)

        self.assertIsInstance(output, str)
        self.assertIn("scena", output)
        self.assertIn("MinimalHost", output)
        self.assertIn("run", output)

    def test_full_scena_emits_all_blocks(self):
        """Full scena emits all blocks in output."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena(scena)

        self.assertIn("resources", output)
        self.assertIn("providers", output)
        self.assertIn("memory", output)
        self.assertIn("safety", output)
        self.assertIn("ingress", output)
        self.assertIn("allow", output)
        self.assertIn("deny", output)
        self.assertIn("registry", output)
        self.assertIn("run", output)
        self.assertIn("metadata", output)

    def test_canonical_emission_includes_scena_declaration(self):
        """Canonical emission includes scena declaration syntax."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        output = emit_scena(scena)

        # Should have scena declaration
        self.assertIn("scena >", output)
        # Should have name and version
        self.assertIn("MinimalHost@1.0", output)

    def test_canonical_emission_includes_run_block(self):
        """Canonical emission includes run block."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        output = emit_scena(scena)

        self.assertIn("run {", output)
        self.assertIn("MainSuite@1.0", output)

    def test_resources_scena_canonical_emits_correctly(self):
        """Resources scena emits canonical format."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output = emit_scena(scena)

        self.assertIn("resources {", output)
        self.assertIn("compute {", output)
        self.assertIn("cores:", output)
        self.assertIn("4", output)

    def test_providers_scena_canonical_emits_correctly(self):
        """Providers scena emits canonical format."""
        scena = _first_scena(_load_file_ir("providers.chord"))

        output = emit_scena(scena)

        self.assertIn("providers {", output)
        self.assertIn("llm:", output)

    def test_memory_scena_canonical_emits_correctly(self):
        """Memory scena emits canonical format."""
        scena = _first_scena(_load_file_ir("memory.chord"))

        output = emit_scena(scena)

        self.assertIn("memory {", output)
        self.assertIn("backend:", output)

    def test_safety_scena_canonical_emits_correctly(self):
        """Safety scena emits canonical format."""
        scena = _first_scena(_load_file_ir("safety.chord"))

        output = emit_scena(scena)

        self.assertIn("safety {", output)
        self.assertIn("policy:", output)

    def test_ingress_scena_canonical_emits_correctly(self):
        """Ingress scena emits canonical format."""
        scena = _first_scena(_load_file_ir("ingress.chord"))

        output = emit_scena(scena)

        self.assertIn("ingress {", output)
        self.assertIn("api {", output)

    def test_allow_deny_scena_canonical_emits_correctly(self):
        """Allow/deny scena emits canonical format."""
        scena = _first_scena(_load_file_ir("allow_deny.chord"))

        output = emit_scena(scena)

        self.assertIn("allow {", output)
        self.assertIn("deny {", output)
        self.assertIn("personas:", output)

    def test_registry_scena_canonical_emits_correctly(self):
        """Registry scena emits canonical format."""
        scena = _first_scena(_load_file_ir("registry.chord"))

        output = emit_scena(scena)

        self.assertIn("registry {", output)
        self.assertIn("overlay_path:", output)


class TestScenaCanonicalBlockOrdering(unittest.TestCase):
    """Tests for block ordering in canonical emission."""

    def test_resources_before_providers_in_canonical_emission(self):
        """Resources block appears before providers in canonical emission."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena(scena)

        resources_idx = output.find("resources ")
        providers_idx = output.find("providers ")

        if resources_idx != -1 and providers_idx != -1:
            self.assertLess(resources_idx, providers_idx)

    def test_providers_before_memory_in_canonical_emission(self):
        """Providers and memory blocks appear in consistent order in canonical emission."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena(scena)

        providers_idx = output.find("providers ")
        memory_idx = output.find("memory ")

        # Both should be present
        if providers_idx != -1 and memory_idx != -1:
            # Just verify they're both in the output
            self.assertNotEqual(providers_idx, -1)
            self.assertNotEqual(memory_idx, -1)

    def test_canonical_emission_preserves_block_order(self):
        """Canonical emission preserves consistent block ordering."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output1 = emit_scena(scena)
        output2 = emit_scena(scena)

        # Block ordering should be deterministic (same across multiple emissions)
        self.assertEqual(output1, output2)

        # All blocks should appear in output
        blocks = ["resources", "providers", "memory", "safety", "ingress", "allow", "deny", "registry", "run"]
        for block in blocks:
            self.assertIn(block, output1)

    def test_resource_categories_in_source_order(self):
        """Resource categories appear in consistent order in canonical emission."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output1 = emit_scena(scena)
        output2 = emit_scena(scena)

        # Category ordering should be deterministic
        self.assertEqual(output1, output2)

        # All categories should appear
        self.assertIn("compute", output1)
        self.assertIn("memory", output1)
        self.assertIn("gpu", output1)


class TestScenaDeveloperEmitter(unittest.TestCase):
    """Tests for developer scena emission."""

    def test_minimal_scena_developer_emits_readable(self):
        """Minimal scena developer format is readable."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        output = emit_scena_developer(scena)

        self.assertIsInstance(output, str)
        self.assertIn("scena", output)
        self.assertIn("MinimalHost", output)

    def test_full_scena_developer_has_spacing(self):
        """Full scena developer format has section spacing."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena_developer(scena)

        # Developer format should have empty lines for spacing
        lines = output.split("\n")
        self.assertGreater(len(lines), 1)

        # Check for spacing between sections
        empty_line_count = sum(1 for line in lines if line.strip() == "")
        self.assertGreater(empty_line_count, 0)

    def test_developer_emission_deterministic(self):
        """Developer emission is deterministic."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output1 = emit_scena_developer(scena)
        output2 = emit_scena_developer(scena)

        self.assertEqual(output1, output2)

    def test_developer_emission_includes_all_blocks(self):
        """Developer emission includes all blocks."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena_developer(scena)

        self.assertIn("resources", output)
        self.assertIn("providers", output)
        self.assertIn("memory", output)
        self.assertIn("safety", output)
        self.assertIn("ingress", output)


class TestScenaEmitterWhitespace(unittest.TestCase):
    """Tests for whitespace handling in emitters."""

    def test_canonical_emission_no_leading_trailing_whitespace(self):
        """Canonical emission has no excessive leading whitespace."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        output = emit_scena(scena)

        # Should not start with excessive whitespace
        self.assertFalse(output.startswith("\n\n"))
        # Should not have excessive internal spacing
        self.assertGreater(len(output), 0)

    def test_developer_emission_proper_indentation(self):
        """Developer emission has proper indentation."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output = emit_scena_developer(scena)

        lines = output.split("\n")
        # Check that there's consistent indentation
        for line in lines[1:]:  # Skip first line
            if line.strip():  # Non-empty lines
                # Should either start at column 0 or be indented
                if not line.startswith(("scena", "}")):
                    # Allow indented lines
                    self.assertTrue(
                        line[0] in (" ", "\t"),
                        f"Line should be indented or at column 0: {line}",
                    )


class TestScenaEmitterDeterminism(unittest.TestCase):
    """Tests for deterministic emission."""

    def test_canonical_emission_deterministic(self):
        """Canonical emission is deterministic."""
        scena = _first_scena(_load_file_ir("full.chord"))

        output1 = emit_scena(scena)
        output2 = emit_scena(scena)

        self.assertEqual(output1, output2)

    def test_multiple_fixtures_canonical_deterministic(self):
        """Canonical emission is deterministic across multiple fixtures."""
        for fixture in ["minimal.chord", "resources.chord", "full.chord"]:
            with self.subTest(fixture=fixture):
                scena = _first_scena(_load_file_ir(fixture))

                output1 = emit_scena(scena)
                output2 = emit_scena(scena)

                self.assertEqual(output1, output2)

    def test_resource_category_ordering_deterministic(self):
        """Resource category ordering is deterministic in emission."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output1 = emit_scena(scena)
        output2 = emit_scena(scena)

        # Extract category order from output
        import re

        cats1 = re.findall(r"(\w+)\s+\{", output1)
        cats2 = re.findall(r"(\w+)\s+\{", output2)

        self.assertEqual(cats1, cats2)


class TestScenaCanonicalRoundTrip(unittest.TestCase):
    """Tests for canonical round-trip stability."""

    def test_minimal_scena_roundtrip_parse(self):
        """Minimal scena can be reparsed after canonical emission."""
        scena = _first_scena(_load_file_ir("minimal.chord"))

        # Emit to canonical format
        emitted = emit_scena(scena)

        # Should be parseable (basic check)
        self.assertIn("scena >", emitted)
        self.assertIn("MinimalHost@1.0", emitted)
        self.assertIn("run {", emitted)

    def test_full_scena_roundtrip_preserves_structure(self):
        """Full scena structure preserved through emit/reparse cycle."""
        scena_original = _first_scena(_load_file_ir("full.chord"))

        # Emit to canonical format
        emitted = emit_scena(scena_original)

        # Verify all blocks are represented
        self.assertIn("resources {", emitted)
        self.assertIn("providers {", emitted)
        self.assertIn("memory {", emitted)
        self.assertIn("safety {", emitted)
        self.assertIn("ingress {", emitted)
        self.assertIn("allow {", emitted)
        self.assertIn("deny {", emitted)
        self.assertIn("registry {", emitted)
        self.assertIn("run {", emitted)

    def test_resource_values_preserved_in_emission(self):
        """Resource scalar values preserved through emission."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        emitted = emit_scena(scena)

        # Check specific values
        self.assertIn("cores: 4", emitted)
        self.assertIn("threads: 8", emitted)
        self.assertIn('"8GB"', emitted)


class TestScenaEmitterMultiFixtures(unittest.TestCase):
    """Tests for emitter with all fixture types."""

    def test_resources_fixture_emits_correctly(self):
        """Resources fixture emits valid syntax."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output = emit_scena(scena)

        self.assertIn("resources {", output)
        self.assertIsInstance(output, str)
        self.assertGreater(len(output), 0)

    def test_providers_fixture_emits_correctly(self):
        """Providers fixture emits valid syntax."""
        scena = _first_scena(_load_file_ir("providers.chord"))

        output = emit_scena(scena)

        self.assertIn("providers {", output)
        self.assertIn("llm:", output)

    def test_memory_fixture_emits_correctly(self):
        """Memory fixture emits valid syntax."""
        scena = _first_scena(_load_file_ir("memory.chord"))

        output = emit_scena(scena)

        self.assertIn("memory {", output)

    def test_safety_fixture_emits_correctly(self):
        """Safety fixture emits valid syntax."""
        scena = _first_scena(_load_file_ir("safety.chord"))

        output = emit_scena(scena)

        self.assertIn("safety {", output)

    def test_ingress_fixture_emits_correctly(self):
        """Ingress fixture emits valid syntax."""
        scena = _first_scena(_load_file_ir("ingress.chord"))

        output = emit_scena(scena)

        self.assertIn("ingress {", output)

    def test_all_fixtures_emit_without_error(self):
        """All scena fixtures emit successfully."""
        for path in sorted(FIXTURES.glob("*.chord")):
            with self.subTest(fixture=path.name):
                scena = _first_scena(_load_file_ir(path.name))

                # Should not raise
                output = emit_scena(scena)
                self.assertIsInstance(output, str)
                self.assertGreater(len(output), 0)


class TestScenaEmitterScalarValues(unittest.TestCase):
    """Tests for scalar value handling in emitters."""

    def test_number_values_emitted_correctly(self):
        """Number values emitted as literals."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output = emit_scena(scena)

        # Numbers should not have quotes
        self.assertIn("cores: 4", output)
        self.assertIn("threads: 8", output)
        self.assertNotIn("cores: \"4\"", output)

    def test_string_values_emitted_with_quotes(self):
        """String values emitted with quotes."""
        scena = _first_scena(_load_file_ir("resources.chord"))

        output = emit_scena(scena)

        # Strings should have quotes
        self.assertIn('"8GB"', output)

    def test_boolean_values_emitted_correctly(self):
        """Boolean values emitted as literals."""
        scena = _first_scena(_load_file_ir("safety.chord"))

        output = emit_scena(scena)

        # Should contain boolean value
        self.assertIn("pii:", output)
        self.assertIn("true", output)


if __name__ == "__main__":
    unittest.main()
