"""End-to-end tests for scena effective IR transformation.

This module tests the full pipeline from scena IR → Effective IR,
including expansions, registry overlays, filtering, and chorus resolution.
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from chord.expansion.engine import apply_expansions
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    AllowEffectiveIR,
    ArtifactPatternIR,
    DenyEffectiveIR,
    ExpansionIR,
    IngressEffectiveIR,
    IngressEntryEffectiveIR,
    MapIR,
    MemoryConfigEffectiveIR,
    NumberIR,
    ProviderConfigEffectiveIR,
    RegistryOverlayEffectiveIR,
    ResourceCategoryEffectiveIR,
    ResourcesEffectiveIR,
    SafetyEffectiveIR,
    ScenaEffectiveIR,
    StringIR,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(name: str):
    """Load ChordFileIR from a fixture file."""
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


def _first_scena(file_ir):
    """Get the first scena declaration from a ChordFileIR."""
    return next(iter(file_ir.scenas.values()))


@dataclass
class _ScenaRegistry:
    """Mock registry for testing scena effective IR building."""

    choruses: dict[str, object]
    registry_entries: Optional[dict[str, object]] = None
    expansions: Optional[dict[str, ExpansionIR]] = None

    def get_chorus(self, key: str) -> object | None:
        """Get a chorus by key."""
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        """Get merged registry entries."""
        return dict(self.registry_entries or {})

    def get_expansions(self) -> dict[str, ExpansionIR]:
        """Get available expansions."""
        return dict(self.expansions or {})


class TestScenaEffectiveIRBasics(unittest.TestCase):
    """Tests for basic scena effective IR building."""

    def test_minimal_fixture_builds_effective_ir(self):
        """Minimal fixture builds ScenaEffectiveIR."""
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective, ScenaEffectiveIR)
        self.assertEqual(effective.name, "MinimalHost")
        self.assertIsNotNone(effective.run)

    def test_full_fixture_builds_all_effective_blocks(self):
        """Full fixture builds all effective IR blocks."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # All blocks should be present
        self.assertIsNotNone(effective.resources)
        self.assertIsNotNone(effective.providers)
        self.assertIsNotNone(effective.memory)
        self.assertIsNotNone(effective.safety)
        self.assertIsNotNone(effective.ingress)
        self.assertIsNotNone(effective.allow)
        self.assertIsNotNone(effective.deny)
        self.assertIsNotNone(effective.registry)
        self.assertIsNotNone(effective.run)
        self.assertIsNotNone(effective.metadata)

    def test_minimal_effective_ir_only_has_required_blocks(self):
        """Minimal effective IR only includes required run block."""
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.run)
        # Optional blocks should be empty
        self.assertEqual(len(effective.resources.categories), 0)


class TestScenaEffectiveIRResourceCategories(unittest.TestCase):
    """Tests for resource category handling in effective IR."""

    def test_resource_categories_appear_in_effective_ir(self):
        """Resource categories appear in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIn("compute", effective.resources.categories)
        self.assertIn("memory", effective.resources.categories)
        self.assertIn("custom.accel", effective.resources.categories)

    def test_nested_resource_categories_preserved(self):
        """Nested resource categories are preserved in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # Verify custom category
        self.assertIn("custom.accel", effective.resources.categories)
        accel = effective.resources.categories["custom.accel"]
        self.assertIsInstance(accel, ResourceCategoryEffectiveIR)

    def test_resource_scalars_correctly_typed_in_effective_ir(self):
        """Resource scalars preserve types in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        compute = effective.resources.categories["compute"]
        self.assertIsInstance(compute.entries["cores"], NumberIR)


class TestScenaEffectiveIRBlocks(unittest.TestCase):
    """Tests for individual effective IR block types."""

    def test_providers_block_in_effective_ir(self):
        """Providers block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective.providers, ProviderConfigEffectiveIR)
        self.assertIn("llm", effective.providers.values)

    def test_memory_block_in_effective_ir(self):
        """Memory block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective.memory, MemoryConfigEffectiveIR)
        self.assertIn("backend", effective.memory.values)

    def test_safety_block_in_effective_ir(self):
        """Safety block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective.safety, SafetyEffectiveIR)
        self.assertIn("policy", effective.safety.values)

    def test_ingress_block_in_effective_ir(self):
        """Ingress block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective.ingress, IngressEffectiveIR)
        self.assertIn("api", effective.ingress.entries)

    def test_allow_deny_blocks_in_effective_ir(self):
        """Allow/deny blocks correctly appear in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective.allow, AllowEffectiveIR)
        self.assertIsInstance(effective.deny, DenyEffectiveIR)
        self.assertIn("personas", effective.allow.patterns)
        self.assertIn("personas", effective.deny.patterns)

    def test_registry_block_in_effective_ir(self):
        """Registry block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.registry)
        self.assertIn("overlay_path", effective.registry.entries)

    def test_metadata_block_in_effective_ir(self):
        """Metadata block correctly appears in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # metadata is a dict in effective IR
        self.assertIsInstance(effective.metadata, dict)
        self.assertIn("owner", effective.metadata)


class TestScenaEffectiveIRChorusResolution(unittest.TestCase):
    """Tests for chorus resolution in effective IR."""

    def test_chorus_resolved_from_registry(self):
        """Chorus is correctly resolved from registry."""
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertEqual(effective.run.name, "MainSuite")
        self.assertEqual(effective.run.version, "1.0")

    def test_chorus_reference_matches_run_declaration(self):
        """Chorus reference in run matches chorus declaration."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # From full.chord: chorus: MainSuite@1.0
        self.assertEqual(effective.run.name, "MainSuite")
        self.assertEqual(effective.run.version, "1.0")


class TestScenaEffectiveIRDeterminism(unittest.TestCase):
    """Tests for deterministic effective IR building."""

    def test_effective_ir_is_deterministic(self):
        """Two builds of same scena produce identical effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective_1 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)
        effective_2 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertEqual(effective_1, effective_2)

    def test_block_ordering_deterministic_in_effective_ir(self):
        """Block ordering is deterministic in effective IR across multiple builds."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective_1 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)
        effective_2 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # Compare category ordering
        cats_1 = list(effective_1.resources.categories.keys())
        cats_2 = list(effective_2.resources.categories.keys())
        self.assertEqual(cats_1, cats_2)

        # Compare ingress ordering
        ing_1 = list(effective_1.ingress.entries.keys())
        ing_2 = list(effective_2.ingress.entries.keys())
        self.assertEqual(ing_1, ing_2)

    def test_resource_category_values_deterministic_in_effective_ir(self):
        """Resource category values are deterministic in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective_1 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)
        effective_2 = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        compute_1 = effective_1.resources.categories["compute"].entries["cores"]
        compute_2 = effective_2.resources.categories["compute"].entries["cores"]
        self.assertEqual(compute_1, compute_2)


class TestScenaEffectiveIRImmutability(unittest.TestCase):
    """Tests for effective IR not mutating source scena."""

    def test_effective_builder_does_not_mutate_source_scena(self):
        """Modifications to effective IR don't affect source scena."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        # Get original value
        original_cores = scena.resources.categories["compute"].entries["cores"]

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # Mutate effective IR
        effective.resources.categories["compute"].entries["cores"] = NumberIR(999)

        # Verify source is unchanged
        self.assertEqual(scena.resources.categories["compute"].entries["cores"], original_cores)
        self.assertEqual(scena.resources.categories["compute"].entries["cores"], NumberIR(4))

    def test_effective_ir_deep_copies_nested_structures(self):
        """Effective IR creates deep copies of nested structures."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        # Modify nested structure in effective IR
        old_value = effective.ingress.entries["api"].fields["entrypoint"]
        effective.ingress.entries["api"].fields["entrypoint"] = StringIR("modified")

        # Verify source is unchanged
        self.assertEqual(scena.ingress.entries["api"].fields["entrypoint"], old_value)


class TestScenaEffectiveIRFilteringAndOverlays(unittest.TestCase):
    """Tests for allow/deny filtering and registry overlays in effective IR."""

    def test_allow_patterns_appear_in_effective_ir(self):
        """Allow patterns are preserved in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIn("personas", effective.allow.patterns)

    def test_deny_patterns_appear_in_effective_ir(self):
        """Deny patterns are preserved in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIn("personas", effective.deny.patterns)

    def test_registry_overlay_entries_appear_in_effective_ir(self):
        """Registry overlay entries are preserved in effective IR."""
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIn("overlay_path", effective.registry.entries)


class TestScenaEffectiveIRMultipleFixtures(unittest.TestCase):
    """Tests for effective IR building with various fixture combinations."""

    def test_resources_fixture_effective_ir(self):
        """Resources fixture builds correct effective IR."""
        file_ir = _load_file_ir("resources.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.resources)
        self.assertEqual(len(effective.resources.categories), 3)

    def test_providers_fixture_effective_ir(self):
        """Providers fixture builds correct effective IR."""
        file_ir = _load_file_ir("providers.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.providers)
        self.assertIn("llm", effective.providers.values)

    def test_memory_fixture_effective_ir(self):
        """Memory fixture builds correct effective IR."""
        file_ir = _load_file_ir("memory.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.memory)
        self.assertIn("backend", effective.memory.values)

    def test_safety_fixture_effective_ir(self):
        """Safety fixture builds correct effective IR."""
        file_ir = _load_file_ir("safety.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.safety)
        self.assertIn("policy", effective.safety.values)

    def test_ingress_fixture_effective_ir(self):
        """Ingress fixture builds correct effective IR."""
        file_ir = _load_file_ir("ingress.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.ingress)
        self.assertIn("api", effective.ingress.entries)

    def test_allow_deny_fixture_effective_ir(self):
        """Allow/deny fixture builds correct effective IR."""
        file_ir = _load_file_ir("allow_deny.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.allow)
        self.assertIsNotNone(effective.deny)

    def test_registry_fixture_effective_ir(self):
        """Registry fixture builds correct effective IR."""
        file_ir = _load_file_ir("registry.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsNotNone(effective.registry)
        self.assertIn("overlay_path", effective.registry.entries)


if __name__ == "__main__":
    unittest.main()
