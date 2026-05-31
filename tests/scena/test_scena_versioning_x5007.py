"""Test suite for X.5.0.7 — Scena Versioning Model."""

import unittest
from dataclasses import FrozenInstanceError

from chorais.scena.versioning import (
    ScenaVersion,
    VersionCompatibility,
    VersionMigrationRule,
    VersionDeprecation,
    parse_version,
    format_version,
    compare_versions,
    is_breaking_change,
    is_compatible,
)


class TestScenaVersionStructure(unittest.TestCase):
    """Test that ScenaVersion has all required fields."""

    def test_scena_version_full_fields(self) -> None:
        """ScenaVersion must support all semantic version components."""
        version = ScenaVersion(
            major=1,
            minor=2,
            patch=3,
            prerelease="alpha",
            build="build.123",
        )
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 2)
        self.assertEqual(version.patch, 3)
        self.assertEqual(version.prerelease, "alpha")
        self.assertEqual(version.build, "build.123")

    def test_scena_version_minimal_fields(self) -> None:
        """ScenaVersion must work with just major/minor/patch."""
        version = ScenaVersion(major=2, minor=0, patch=0)
        self.assertEqual(version.major, 2)
        self.assertEqual(version.minor, 0)
        self.assertEqual(version.patch, 0)
        self.assertIsNone(version.prerelease)
        self.assertIsNone(version.build)

    def test_scena_version_prerelease(self) -> None:
        """ScenaVersion must support prerelease versions."""
        version = ScenaVersion(major=1, minor=0, patch=0, prerelease="beta")
        self.assertEqual(version.prerelease, "beta")

    def test_scena_version_build_metadata(self) -> None:
        """ScenaVersion must support build metadata."""
        version = ScenaVersion(major=1, minor=0, patch=0, build="sha.abc123")
        self.assertEqual(version.build, "sha.abc123")


class TestScenaVersionImmutability(unittest.TestCase):
    """Test that ScenaVersion is immutable."""

    def test_scena_version_is_frozen(self) -> None:
        """ScenaVersion must be immutable."""
        version = ScenaVersion(major=1, minor=0, patch=0)
        with self.assertRaises(FrozenInstanceError):
            version.major = 2  # type: ignore


class TestVersionParsing(unittest.TestCase):
    """Test version parsing from strings."""

    def test_parse_version_basic(self) -> None:
        """parse_version() must parse basic semantic version."""
        version = parse_version("1.2.3")
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 2)
        self.assertEqual(version.patch, 3)
        self.assertIsNone(version.prerelease)
        self.assertIsNone(version.build)

    def test_parse_version_with_prerelease(self) -> None:
        """parse_version() must parse prerelease versions."""
        version = parse_version("1.2.3-alpha")
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 2)
        self.assertEqual(version.patch, 3)
        self.assertEqual(version.prerelease, "alpha")
        self.assertIsNone(version.build)

    def test_parse_version_with_build(self) -> None:
        """parse_version() must parse build metadata."""
        version = parse_version("2.0.0+build123")
        self.assertEqual(version.major, 2)
        self.assertEqual(version.minor, 0)
        self.assertEqual(version.patch, 0)
        self.assertIsNone(version.prerelease)
        self.assertEqual(version.build, "build123")

    def test_parse_version_with_prerelease_and_build(self) -> None:
        """parse_version() must parse both prerelease and build."""
        version = parse_version("1.0.0-alpha+exp.sha.5114f85")
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 0)
        self.assertEqual(version.patch, 0)
        self.assertEqual(version.prerelease, "alpha")
        self.assertEqual(version.build, "exp.sha.5114f85")

    def test_parse_version_shorthand(self) -> None:
        """parse_version() must handle shorthand versions."""
        version = parse_version("1.0")
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 0)
        self.assertEqual(version.patch, 0)

    def test_parse_version_single_number(self) -> None:
        """parse_version() must handle single version number."""
        version = parse_version("1")
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 0)
        self.assertEqual(version.patch, 0)


class TestVersionFormatting(unittest.TestCase):
    """Test version formatting."""

    def test_format_version_basic(self) -> None:
        """format_version() must format basic version."""
        version = ScenaVersion(major=1, minor=2, patch=3)
        formatted = format_version(version)
        self.assertEqual(formatted, "1.2.3")

    def test_format_version_with_prerelease(self) -> None:
        """format_version() must include prerelease."""
        version = ScenaVersion(
            major=1, minor=2, patch=3, prerelease="alpha"
        )
        formatted = format_version(version)
        self.assertEqual(formatted, "1.2.3-alpha")

    def test_format_version_with_build(self) -> None:
        """format_version() must include build metadata."""
        version = ScenaVersion(
            major=2, minor=0, patch=0, build="build123"
        )
        formatted = format_version(version)
        self.assertEqual(formatted, "2.0.0+build123")

    def test_format_version_full(self) -> None:
        """format_version() must format complete version."""
        version = ScenaVersion(
            major=1,
            minor=0,
            patch=0,
            prerelease="beta",
            build="sha.abc",
        )
        formatted = format_version(version)
        self.assertEqual(formatted, "1.0.0-beta+sha.abc")

    def test_format_version_str_method(self) -> None:
        """ScenaVersion.__str__() should equal format_version()."""
        version = ScenaVersion(major=2, minor=1, patch=0, prerelease="rc1")
        self.assertEqual(str(version), format_version(version))


class TestVersionComparison(unittest.TestCase):
    """Test version comparison."""

    def test_compare_versions_less_than(self) -> None:
        """compare_versions() must return -1 for less than."""
        a = ScenaVersion(1, 0, 0)
        b = ScenaVersion(2, 0, 0)
        self.assertEqual(compare_versions(a, b), -1)

    def test_compare_versions_equal(self) -> None:
        """compare_versions() must return 0 for equal."""
        a = ScenaVersion(1, 2, 3)
        b = ScenaVersion(1, 2, 3)
        self.assertEqual(compare_versions(a, b), 0)

    def test_compare_versions_greater_than(self) -> None:
        """compare_versions() must return 1 for greater than."""
        a = ScenaVersion(2, 0, 0)
        b = ScenaVersion(1, 0, 0)
        self.assertEqual(compare_versions(a, b), 1)

    def test_compare_versions_major(self) -> None:
        """compare_versions() must compare by major first."""
        a = ScenaVersion(1, 9, 9)
        b = ScenaVersion(2, 0, 0)
        self.assertEqual(compare_versions(a, b), -1)

    def test_compare_versions_minor(self) -> None:
        """compare_versions() must compare by minor second."""
        a = ScenaVersion(1, 1, 9)
        b = ScenaVersion(1, 2, 0)
        self.assertEqual(compare_versions(a, b), -1)

    def test_compare_versions_patch(self) -> None:
        """compare_versions() must compare by patch third."""
        a = ScenaVersion(1, 1, 1)
        b = ScenaVersion(1, 1, 2)
        self.assertEqual(compare_versions(a, b), -1)

    def test_version_ordering_operators(self) -> None:
        """ScenaVersion must support comparison operators."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(2, 0, 0)
        self.assertLess(v1, v2)
        self.assertLessEqual(v1, v2)
        self.assertGreater(v2, v1)
        self.assertGreaterEqual(v2, v1)
        self.assertEqual(v1, v1)
        self.assertNotEqual(v1, v2)


class TestBreakingChangeDetection(unittest.TestCase):
    """Test breaking change detection."""

    def test_is_breaking_change_major_bump(self) -> None:
        """is_breaking_change() must return True for major version bump."""
        from_v = ScenaVersion(1, 0, 0)
        to_v = ScenaVersion(2, 0, 0)
        self.assertTrue(is_breaking_change(from_v, to_v))

    def test_is_breaking_change_minor_not_breaking(self) -> None:
        """is_breaking_change() must return False for minor version bump."""
        from_v = ScenaVersion(1, 0, 0)
        to_v = ScenaVersion(1, 1, 0)
        self.assertFalse(is_breaking_change(from_v, to_v))

    def test_is_breaking_change_patch_not_breaking(self) -> None:
        """is_breaking_change() must return False for patch version bump."""
        from_v = ScenaVersion(1, 0, 0)
        to_v = ScenaVersion(1, 0, 1)
        self.assertFalse(is_breaking_change(from_v, to_v))

    def test_is_breaking_change_prerelease_not_breaking(self) -> None:
        """is_breaking_change() must not consider prerelease as breaking."""
        from_v = ScenaVersion(1, 0, 0)
        to_v = ScenaVersion(1, 0, 0, prerelease="alpha")
        self.assertFalse(is_breaking_change(from_v, to_v))


class TestCompatibilityCheck(unittest.TestCase):
    """Test compatibility checking."""

    def test_is_compatible_same_major(self) -> None:
        """is_compatible() must return True for same major version."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(1, 1, 0)
        self.assertTrue(is_compatible(v1, v2))

    def test_is_compatible_different_major(self) -> None:
        """is_compatible() must return False for different major version."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(2, 0, 0)
        self.assertFalse(is_compatible(v1, v2))

    def test_is_compatible_same_version(self) -> None:
        """is_compatible() must return True for same version."""
        v1 = ScenaVersion(1, 2, 3)
        v2 = ScenaVersion(1, 2, 3)
        self.assertTrue(is_compatible(v1, v2))


class TestVersionCompatibilityStructure(unittest.TestCase):
    """Test VersionCompatibility structure."""

    def test_version_compatibility_compatible(self) -> None:
        """VersionCompatibility must represent compatible versions."""
        compat = VersionCompatibility(
            is_compatible=True,
            reason="Same major version",
            warnings=["Minor API differences"],
        )
        self.assertTrue(compat.is_compatible)
        self.assertEqual(compat.reason, "Same major version")
        self.assertTrue(compat.has_warnings)
        self.assertFalse(compat.has_breaking_changes)

    def test_version_compatibility_incompatible(self) -> None:
        """VersionCompatibility must represent incompatible versions."""
        compat = VersionCompatibility(
            is_compatible=False,
            reason="Major version mismatch",
            breaking_changes=["Stage type changed", "Transition format changed"],
        )
        self.assertFalse(compat.is_compatible)
        self.assertTrue(compat.has_breaking_changes)

    def test_version_compatibility_to_dict(self) -> None:
        """VersionCompatibility.to_dict() should serialize."""
        compat = VersionCompatibility(
            is_compatible=True,
            breaking_changes=[],
            warnings=["Deprecation notice"],
        )
        d = compat.to_dict()
        self.assertEqual(d["is_compatible"], True)
        self.assertEqual(d["warnings"], ["Deprecation notice"])

    def test_version_compatibility_is_frozen(self) -> None:
        """VersionCompatibility must be immutable."""
        compat = VersionCompatibility(is_compatible=True)
        with self.assertRaises(FrozenInstanceError):
            compat.is_compatible = False  # type: ignore


class TestVersionMigrationRuleStructure(unittest.TestCase):
    """Test VersionMigrationRule structure."""

    def test_version_migration_rule_full(self) -> None:
        """VersionMigrationRule must have all required fields."""
        from_v = ScenaVersion(1, 0, 0)
        to_v = ScenaVersion(1, 1, 0)
        rule = VersionMigrationRule(
            from_version=from_v,
            to_version=to_v,
            description="Add metadata support",
            migration_steps=[
                "1. Validate metadata field",
                "2. Convert metadata",
            ],
        )
        self.assertEqual(rule.from_version, from_v)
        self.assertEqual(rule.to_version, to_v)
        self.assertEqual(rule.description, "Add metadata support")
        self.assertEqual(len(rule.migration_steps), 2)

    def test_version_migration_rule_is_applicable(self) -> None:
        """is_applicable_to() must check source version."""
        rule = VersionMigrationRule(
            from_version=ScenaVersion(1, 0, 0),
            to_version=ScenaVersion(1, 1, 0),
            description="Test",
        )
        self.assertTrue(rule.is_applicable_to(ScenaVersion(1, 0, 0)))
        self.assertFalse(rule.is_applicable_to(ScenaVersion(1, 0, 1)))

    def test_version_migration_rule_to_dict(self) -> None:
        """VersionMigrationRule.to_dict() should serialize."""
        rule = VersionMigrationRule(
            from_version=ScenaVersion(1, 0, 0),
            to_version=ScenaVersion(1, 1, 0),
            description="Migration",
        )
        d = rule.to_dict()
        self.assertEqual(d["description"], "Migration")
        self.assertIn("from_version", d)
        self.assertIn("to_version", d)

    def test_version_migration_rule_is_frozen(self) -> None:
        """VersionMigrationRule must be immutable."""
        rule = VersionMigrationRule(
            from_version=ScenaVersion(1, 0, 0),
            to_version=ScenaVersion(1, 1, 0),
            description="Test",
        )
        with self.assertRaises(FrozenInstanceError):
            rule.description = "Modified"  # type: ignore


class TestVersionDeprecationStructure(unittest.TestCase):
    """Test VersionDeprecation structure."""

    def test_version_deprecation_full(self) -> None:
        """VersionDeprecation must have all fields."""
        depr = VersionDeprecation(
            version=ScenaVersion(1, 0, 0),
            deprecated_features=["old_field", "old_method"],
            removal_version=ScenaVersion(2, 0, 0),
            notes="Use new_field instead",
        )
        self.assertEqual(depr.version, ScenaVersion(1, 0, 0))
        self.assertEqual(len(depr.deprecated_features), 2)
        self.assertTrue(depr.has_removal_timeline)
        self.assertEqual(depr.removal_version, ScenaVersion(2, 0, 0))

    def test_version_deprecation_no_removal_timeline(self) -> None:
        """VersionDeprecation works without removal_version."""
        depr = VersionDeprecation(
            version=ScenaVersion(1, 5, 0),
            deprecated_features=["feature_x"],
        )
        self.assertFalse(depr.has_removal_timeline)

    def test_version_deprecation_to_dict(self) -> None:
        """VersionDeprecation.to_dict() should serialize."""
        depr = VersionDeprecation(
            version=ScenaVersion(1, 0, 0),
            deprecated_features=["old_feature"],
        )
        d = depr.to_dict()
        self.assertIn("version", d)
        self.assertEqual(d["deprecated_features"], ["old_feature"])

    def test_version_deprecation_is_frozen(self) -> None:
        """VersionDeprecation must be immutable."""
        depr = VersionDeprecation(
            version=ScenaVersion(1, 0, 0),
        )
        with self.assertRaises(FrozenInstanceError):
            depr.notes = "Modified"  # type: ignore


class TestVersionSerialization(unittest.TestCase):
    """Test version serialization."""

    def test_scena_version_to_dict(self) -> None:
        """ScenaVersion.to_dict() should serialize."""
        version = ScenaVersion(
            major=1,
            minor=2,
            patch=3,
            prerelease="alpha",
            build="build.1",
        )
        d = version.to_dict()
        self.assertEqual(d["major"], 1)
        self.assertEqual(d["minor"], 2)
        self.assertEqual(d["patch"], 3)
        self.assertEqual(d["prerelease"], "alpha")
        self.assertEqual(d["build"], "build.1")

    def test_scena_version_to_dict_minimal(self) -> None:
        """ScenaVersion.to_dict() should handle minimal version."""
        version = ScenaVersion(major=2, minor=0, patch=0)
        d = version.to_dict()
        self.assertIsNone(d["prerelease"])
        self.assertIsNone(d["build"])


class TestAcceptanceCriteria(unittest.TestCase):
    """Test X.5.0.7 acceptance criteria."""

    def test_versioning_classes_exist(self) -> None:
        """All versioning classes must exist and be constructible."""
        v = ScenaVersion(1, 0, 0)
        c = VersionCompatibility(is_compatible=True)
        m = VersionMigrationRule(
            from_version=v,
            to_version=v,
            description="Test",
        )
        d = VersionDeprecation(version=v)
        # All must be instances of the correct types
        self.assertIsInstance(v, ScenaVersion)
        self.assertIsInstance(c, VersionCompatibility)
        self.assertIsInstance(m, VersionMigrationRule)
        self.assertIsInstance(d, VersionDeprecation)

    def test_versioning_classes_are_immutable(self) -> None:
        """All versioning classes must be frozen."""
        v = ScenaVersion(1, 0, 0)
        c = VersionCompatibility(is_compatible=True)
        m = VersionMigrationRule(
            from_version=v,
            to_version=ScenaVersion(1, 1, 0),
            description="Test",
        )
        d = VersionDeprecation(version=v)
        
        # Test ScenaVersion immutability
        with self.assertRaises(FrozenInstanceError):
            v.major = 2  # type: ignore
        
        # Test VersionCompatibility immutability
        with self.assertRaises(FrozenInstanceError):
            c.is_compatible = False  # type: ignore
        
        # Test VersionMigrationRule immutability
        with self.assertRaises(FrozenInstanceError):
            m.description = "Modified"  # type: ignore
        
        # Test VersionDeprecation immutability
        with self.assertRaises(FrozenInstanceError):
            d.version = ScenaVersion(2, 0, 0)  # type: ignore

    def test_versioning_classes_are_serializable(self) -> None:
        """All versioning classes must serialize to dict."""
        v = ScenaVersion(1, 0, 0)
        c = VersionCompatibility(is_compatible=True)
        m = VersionMigrationRule(
            from_version=v,
            to_version=ScenaVersion(1, 1, 0),
            description="Test",
        )
        d = VersionDeprecation(version=v)
        for obj in [v, c, m, d]:
            result = obj.to_dict()
            self.assertIsInstance(result, dict)

    def test_helper_functions_exist(self) -> None:
        """All helper functions must exist and be callable."""
        funcs = [
            parse_version,
            format_version,
            compare_versions,
            is_breaking_change,
            is_compatible,
        ]
        for func in funcs:
            self.assertTrue(callable(func))

    def test_version_parsing_works(self) -> None:
        """Version parsing must work correctly."""
        v1 = parse_version("1.0.0")
        v2 = parse_version("1.2.3-alpha")
        v3 = parse_version("2.0.0+build123")
        self.assertEqual(v1.major, 1)
        self.assertEqual(v2.prerelease, "alpha")
        self.assertEqual(v3.build, "build123")

    def test_version_formatting_works(self) -> None:
        """Version formatting must work correctly."""
        v = ScenaVersion(1, 2, 3, "beta", "sha.abc")
        formatted = format_version(v)
        self.assertEqual(formatted, "1.2.3-beta+sha.abc")

    def test_version_comparison_works(self) -> None:
        """Version comparison must work correctly."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(2, 0, 0)
        self.assertEqual(compare_versions(v1, v2), -1)
        self.assertEqual(compare_versions(v2, v1), 1)
        self.assertEqual(compare_versions(v1, v1), 0)

    def test_breaking_change_detection_works(self) -> None:
        """Breaking change detection must work correctly."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(2, 0, 0)
        v3 = ScenaVersion(1, 1, 0)
        self.assertTrue(is_breaking_change(v1, v2))
        self.assertFalse(is_breaking_change(v1, v3))

    def test_compatibility_check_works(self) -> None:
        """Compatibility checking must work correctly."""
        v1 = ScenaVersion(1, 0, 0)
        v2 = ScenaVersion(1, 1, 0)
        v3 = ScenaVersion(2, 0, 0)
        self.assertTrue(is_compatible(v1, v2))
        self.assertFalse(is_compatible(v1, v3))

    def test_versioning_ready_for_x5_6_and_x5_7(self) -> None:
        """Versioning model must be ready for X.5.6 and X.5.7."""
        # X.5.6 will use these for compatibility checks
        compat = VersionCompatibility(
            is_compatible=True,
            breaking_changes=[],
            warnings=[],
        )
        self.assertFalse(compat.has_breaking_changes)

        # X.5.7 will use these for migrations
        migration = VersionMigrationRule(
            from_version=ScenaVersion(1, 0, 0),
            to_version=ScenaVersion(1, 1, 0),
            description="Add feature",
            migration_steps=["Step 1"],
        )
        self.assertTrue(
            migration.is_applicable_to(ScenaVersion(1, 0, 0))
        )

        # Deprecation tracking
        deprecation = VersionDeprecation(
            version=ScenaVersion(1, 0, 0),
            deprecated_features=["old"],
            removal_version=ScenaVersion(2, 0, 0),
        )
        self.assertTrue(deprecation.has_removal_timeline)


if __name__ == "__main__":
    unittest.main()
