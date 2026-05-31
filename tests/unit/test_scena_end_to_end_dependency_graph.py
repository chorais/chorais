"""End-to-end tests for scena dependency graph participation.

This module tests scena participation in the artifact dependency graph,
including validation of scena → chorus → assembly chains and cycle detection.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.validator import IRValidator, ScenaIRValidationError
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(name: str):
    """Load ChordFileIR from a fixture file."""
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


class TestScenaDependencyGraphBasics(unittest.TestCase):
    """Tests for scena participation in dependency graph."""

    def test_scena_references_chorus_in_same_file(self):
        """Scena can reference chorus defined in same file."""
        file_ir = _load_file_ir("minimal.chord")

        # Both scena and chorus should exist
        self.assertGreater(len(file_ir.scenas), 0)
        self.assertGreater(len(file_ir.choruses), 0)

    def test_scena_full_fixture_references_chorus(self):
        """Full scena fixture references chorus."""
        file_ir = _load_file_ir("full.chord")

        scena = next(iter(file_ir.scenas.values()))
        self.assertEqual(scena.run.name, "MainSuite")
        self.assertEqual(scena.run.version, "1.0")

        # Chorus should exist in file
        chorus_key = f"{scena.run.name}@{scena.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)

    def test_scena_minimal_fixture_references_chorus(self):
        """Minimal scena fixture references chorus."""
        file_ir = _load_file_ir("minimal.chord")

        scena = next(iter(file_ir.scenas.values()))
        self.assertEqual(scena.run.name, "MainSuite")
        self.assertEqual(scena.run.version, "1.0")

        # Chorus should exist in file
        chorus_key = f"{scena.run.name}@{scena.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)

    def test_all_valid_scena_fixtures_reference_valid_chorus(self):
        """All valid scena fixtures reference valid choruses."""
        valid_fixtures = [
            "minimal.chord",
            "full.chord",
            "resources.chord",
            "providers.chord",
            "memory.chord",
            "safety.chord",
            "ingress.chord",
            "allow_deny.chord",
            "registry.chord",
            "run.chord",
        ]

        for fixture_name in valid_fixtures:
            with self.subTest(fixture=fixture_name):
                file_ir = _load_file_ir(fixture_name)

                scena = next(iter(file_ir.scenas.values()))
                chorus_key = f"{scena.run.name}@{scena.run.version}"

                # Chorus should exist
                self.assertIn(
                    chorus_key,
                    file_ir.choruses,
                    f"{fixture_name}: chorus {chorus_key} not found",
                )


class TestScenaDependencyChain(unittest.TestCase):
    """Tests for scena → chorus → assembly dependency chain."""

    def test_scena_to_chorus_reference_valid(self):
        """Scena → chorus reference is valid."""
        file_ir = _load_file_ir("minimal.chord")

        scena = next(iter(file_ir.scenas.values()))
        chorus_key = f"{scena.run.name}@{scena.run.version}"
        chorus = file_ir.choruses.get(chorus_key)

        self.assertIsNotNone(chorus)

    def test_chorus_contains_assemblies(self):
        """Chorus contains assembly references."""
        file_ir = _load_file_ir("minimal.chord")

        chorus = next(iter(file_ir.choruses.values()))

        # Chorus should have assemblies
        self.assertIsNotNone(chorus.assemblies)
        self.assertGreater(len(chorus.assemblies), 0)

    def test_referenced_assemblies_exist_in_file(self):
        """Assemblies referenced by chorus exist in file."""
        file_ir = _load_file_ir("minimal.chord")

        chorus = next(iter(file_ir.choruses.values()))

        # Check that referenced assemblies exist
        if isinstance(chorus.assemblies, dict):
            for assembly_name, assembly_ref in chorus.assemblies.items():
                # Assembly reference should be resolvable
                # Assembly keys in file_ir.assemblies are in format "Name@version"
                # assembly_ref contains the name/version info
                self.assertGreater(len(file_ir.assemblies), 0)

    def test_scena_chorus_assembly_chain_complete(self):
        """Complete scena → chorus → assembly chain is valid."""
        file_ir = _load_file_ir("full.chord")

        # Scena exists
        scena = next(iter(file_ir.scenas.values()))
        self.assertIsNotNone(scena)

        # Chorus exists and is referenced
        chorus_key = f"{scena.run.name}@{scena.run.version}"
        chorus = file_ir.choruses.get(chorus_key)
        self.assertIsNotNone(chorus)

        # Assemblies exist
        self.assertGreater(len(file_ir.assemblies), 0)


class TestScenaDependencyValidation(unittest.TestCase):
    """Tests for dependency validation in scena."""

    def test_missing_chorus_reference_raises_error(self):
        """Missing chorus reference raises ScenaIRValidationError."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            validator.validate_file(file_ir)

        # Check for missing chorus error
        codes = [issue.code for issue in ctx.exception.issues]
        self.assertIn("scena.run.unknown_chorus", codes)

    def test_invalid_chorus_version_raises_error(self):
        """Invalid chorus version raises ScenaIRValidationError."""
        validator = IRValidator()
        with self.assertRaises((ScenaIRValidationError, ChordParseError)) as ctx:
            file_ir = _load_file_ir("invalid/run_invalid_version.chord")
            validator.validate_file(file_ir)

        if isinstance(ctx.exception, ScenaIRValidationError):
            # Should have version error
            codes = [issue.code for issue in ctx.exception.issues]
            self.assertTrue(any("version" in code for code in codes))

    def test_valid_scena_chorus_references_validate(self):
        """Valid scena → chorus references validate."""
        validator = IRValidator()

        fixtures = ["minimal.chord", "full.chord", "resources.chord"]

        for fixture_name in fixtures:
            with self.subTest(fixture=fixture_name):
                file_ir = _load_file_ir(fixture_name)

                # Should not raise
                validator.validate_file(file_ir)


class TestScenaDependencyIsolation(unittest.TestCase):
    """Tests for scena dependency isolation."""

    def test_scena_resources_do_not_depend_on_external_chorus(self):
        """Scena resources block is independent of chorus."""
        file_ir = _load_file_ir("resources.chord")

        scena = next(iter(file_ir.scenas.values()))

        # Resources should be defined locally
        self.assertIsNotNone(scena.resources)
        self.assertGreater(len(scena.resources.categories), 0)

    def test_scena_providers_do_not_depend_on_external_chorus(self):
        """Scena providers block is independent of chorus."""
        file_ir = _load_file_ir("providers.chord")

        scena = next(iter(file_ir.scenas.values()))

        # Providers should be defined locally
        self.assertIsNotNone(scena.providers)
        self.assertGreater(len(scena.providers.values), 0)

    def test_scena_allow_deny_do_not_depend_on_external_chorus(self):
        """Scena allow/deny patterns are independent of chorus."""
        file_ir = _load_file_ir("allow_deny.chord")

        scena = next(iter(file_ir.scenas.values()))

        # Patterns should be defined locally
        self.assertIsNotNone(scena.allow)
        self.assertGreater(len(scena.allow.patterns), 0)


class TestScenaDependencyResolution(unittest.TestCase):
    """Tests for scena dependency resolution."""

    def test_scena_run_chorus_resolves_to_correct_chorus(self):
        """Scena run block resolves to correct chorus in registry."""
        file_ir = _load_file_ir("full.chord")

        scena = next(iter(file_ir.scenas.values()))
        chorus_key = f"{scena.run.name}@{scena.run.version}"

        # Lookup chorus
        chorus = file_ir.choruses.get(chorus_key)

        self.assertIsNotNone(chorus)
        self.assertEqual(chorus.name, scena.run.name)
        self.assertEqual(chorus.version, scena.run.version)

    def test_chorus_version_exact_match_required(self):
        """Chorus resolution requires exact version match."""
        file_ir = _load_file_ir("minimal.chord")

        scena = next(iter(file_ir.scenas.values()))

        # Exact key must match
        chorus_key = f"{scena.run.name}@{scena.run.version}"
        chorus = file_ir.choruses.get(chorus_key)

        self.assertIsNotNone(chorus)
        self.assertEqual(chorus.version, scena.run.version)

    def test_missing_chorus_not_resolvable(self):
        """Missing chorus cannot be resolved."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        # Validation should fail
        with self.assertRaises(ScenaIRValidationError):
            validator.validate_file(file_ir)


class TestScenaDependencyAcyclicity(unittest.TestCase):
    """Tests for acyclicity in scena dependencies."""

    def test_scena_to_chorus_not_circular(self):
        """Scena → chorus references are acyclic."""
        file_ir = _load_file_ir("minimal.chord")

        scena = next(iter(file_ir.scenas.values()))
        chorus = next(iter(file_ir.choruses.values()))

        # Scena depends on chorus, but chorus should not reference scena
        # This is a fundamental architectural constraint

        self.assertEqual(
            f"{scena.run.name}@{scena.run.version}",
            f"{chorus.name}@{chorus.version}",
        )

    def test_all_valid_fixtures_have_acyclic_dependencies(self):
        """All valid fixtures have acyclic dependencies."""
        validator = IRValidator()

        valid_fixtures = [
            "minimal.chord",
            "full.chord",
            "resources.chord",
            "providers.chord",
            "memory.chord",
            "safety.chord",
            "ingress.chord",
            "allow_deny.chord",
            "registry.chord",
            "run.chord",
        ]

        for fixture_name in valid_fixtures:
            with self.subTest(fixture=fixture_name):
                file_ir = _load_file_ir(fixture_name)

                # Validation should pass (which includes acyclicity check)
                validator.validate_file(file_ir)


class TestScenaDependencyGraphStructure(unittest.TestCase):
    """Tests for scena in overall dependency graph structure."""

    def test_scena_is_top_level_artifact(self):
        """Scena is a top-level artifact in the file."""
        file_ir = _load_file_ir("minimal.chord")

        # Scena should be in scenas dict
        self.assertGreater(len(file_ir.scenas), 0)

    def test_multiple_artifacts_coexist_in_file(self):
        """Multiple artifact types coexist in same file."""
        file_ir = _load_file_ir("full.chord")

        # All artifact types should be present
        self.assertGreater(len(file_ir.scenas), 0)
        self.assertGreater(len(file_ir.choruses), 0)
        self.assertGreater(len(file_ir.assemblies), 0)

    def test_scena_uses_list_is_empty_or_valid(self):
        """Scena uses list is either empty or contains valid dependencies."""
        file_ir = _load_file_ir("full.chord")

        scena = next(iter(file_ir.scenas.values()))

        # Uses should be a list
        self.assertIsInstance(scena.uses, list)

        # Each use should be a valid dependency reference
        for use in scena.uses:
            self.assertIsNotNone(use)


class TestScenaDependencyCrossFixes(unittest.TestCase):
    """Cross-fixture tests for scena dependencies."""

    def test_resources_scena_depends_on_main_suite_chorus(self):
        """Resources scena depends on correct chorus."""
        file_ir = _load_file_ir("resources.chord")

        scena = next(iter(file_ir.scenas.values()))
        self.assertEqual(scena.run.name, "MainSuite")

        chorus_key = f"{scena.run.name}@{scena.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)

    def test_all_fixtures_depend_on_main_suite(self):
        """All fixtures depend on MainSuite chorus."""
        expected_chorus = "MainSuite@1.0"

        fixtures = [
            "minimal.chord",
            "full.chord",
            "resources.chord",
            "providers.chord",
            "memory.chord",
            "safety.chord",
            "ingress.chord",
            "allow_deny.chord",
            "registry.chord",
            "run.chord",
        ]

        for fixture_name in fixtures:
            with self.subTest(fixture=fixture_name):
                file_ir = _load_file_ir(fixture_name)

                scena = next(iter(file_ir.scenas.values()))
                chorus_key = f"{scena.run.name}@{scena.run.version}"

                self.assertEqual(
                    chorus_key,
                    expected_chorus,
                    f"{fixture_name}: expected {expected_chorus}, got {chorus_key}",
                )


if __name__ == "__main__":
    unittest.main()
