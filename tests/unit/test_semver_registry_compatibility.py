"""Tests for semantic version registry compatibility.

Tests that 2-part versions (1.0) work with 3-part versions (1.0.0)
and that lookups work across version formats.
"""

import unittest
from datetime import datetime, timezone
from unittest.mock import Mock, MagicMock

from chorais.registry.base_registry import (
    _normalize_semver,
    _get_version_variants,
    BaseCategoryRegistry,
)
from chorais.registry_entry_boundary_adapter import RegistryEntry
from chorais.scena.versioning import ScenaVersion


class TestSemverNormalization(unittest.TestCase):
    """Test semver normalization function."""

    def test_normalize_2_part_to_3_part(self) -> None:
        """2-part version should expand to 3-part."""
        assert _normalize_semver("1.0") == "1.0.0"
        assert _normalize_semver("2.5") == "2.5.0"
        assert _normalize_semver("0.1") == "0.1.0"

    def test_normalize_3_part_stays_same(self) -> None:
        """3-part version should remain unchanged."""
        assert _normalize_semver("1.0.0") == "1.0.0"
        assert _normalize_semver("2.5.10") == "2.5.10"
        assert _normalize_semver("0.0.1") == "0.0.1"

    def test_normalize_with_prerelease(self) -> None:
        """Version with prerelease should normalize correctly."""
        assert _normalize_semver("1.0-alpha") == "1.0.0-alpha"
        assert _normalize_semver("1.0.0-beta") == "1.0.0-beta"

    def test_normalize_with_build(self) -> None:
        """Version with build metadata should normalize correctly."""
        assert _normalize_semver("1.0+build123") == "1.0.0+build123"
        assert _normalize_semver("1.0.0+sha.5114f85") == "1.0.0+sha.5114f85"

    def test_normalize_with_prerelease_and_build(self) -> None:
        """Version with both prerelease and build should normalize correctly."""
        assert _normalize_semver("1.0-alpha+build") == "1.0.0-alpha+build"
        assert _normalize_semver("1.0.0-alpha+exp.sha.5114f85") == "1.0.0-alpha+exp.sha.5114f85"

    def test_normalize_invalid_version(self) -> None:
        """Invalid version should be returned unchanged."""
        assert _normalize_semver("invalid") == "invalid"
        assert _normalize_semver("v1.0.0") == "v1.0.0"
        assert _normalize_semver("") == ""
        assert _normalize_semver(None) is None


class TestVersionVariants(unittest.TestCase):
    """Test version variant generation for lookup."""

    def test_2_part_version_variants(self) -> None:
        """2-part version should generate both 2 and 3-part variants."""
        variants = _get_version_variants("researcher@1.0")
        assert "researcher@1.0" in variants
        assert "researcher@1.0.0" in variants

    def test_3_part_version_variants(self) -> None:
        """3-part version should generate both 3 and 2-part variants."""
        variants = _get_version_variants("researcher@1.0.0")
        assert "researcher@1.0.0" in variants
        assert "researcher@1.0" in variants

    def test_variants_with_prerelease(self) -> None:
        """Version with prerelease should handle variants correctly."""
        variants = _get_version_variants("researcher@1.0-alpha")
        # Should include both 2 and 3-part forms with prerelease
        assert any("1.0" in v for v in variants)

    def test_no_version_separator(self) -> None:
        """Name without @ should return as-is."""
        variants = _get_version_variants("researcher")
        assert variants == ["researcher"]

    def test_invalid_name_version_format(self) -> None:
        """Invalid format should return safely."""
        variants = _get_version_variants("invalid@@format")
        # Should still return something (at least the input)
        assert "invalid@@format" in variants


class MockCategoryRegistry(BaseCategoryRegistry[str, None]):
    """Mock registry for testing."""

    category_name = "test_category"

    def _validate_capabilities(self, capabilities: None) -> None:
        pass

    def _normalize_metadata_extensions(self, metadata: dict) -> dict:
        return metadata

    def _apply_protection_defaults(
        self, name: str, metadata_extensions: dict
    ) -> None:
        pass

    def _enforce_registration_guards(
        self,
        name: str,
        adapter: str,
        metadata_extensions: dict,
        source: str,
        namespace: str,
    ) -> None:
        pass

    def _validate_metadata_extensions(self, metadata: dict) -> None:
        pass

    def _build_entry(
        self,
        name: str,
        adapter: str,
        capabilities: None,
        metadata_extensions: dict,
        boundary: str,
        source: str,
        namespace: str,
    ) -> RegistryEntry:
        # Parse version from name
        parsed_name, version_str = name.split("@", 1) if "@" in name else (name, "1.0.0")
        version = ScenaVersion.parse(version_str)
        
        return RegistryEntry(
            id=name,
            category="test_category",
            namespace=namespace,
            version=version,
            adapter_config={"adapter": adapter},
            metadata_extensions=metadata_extensions,
        )

    def _diagnostic_code(self, short_code: str) -> str:
        """Return diagnostic code for testing."""
        return f"X7TEST{short_code}"


class TestRegistryVersionLookup(unittest.TestCase):
    """Test registry version lookup with semver compatibility."""

    def setUp(self) -> None:
        """Set up test registry."""
        self.registry = MockCategoryRegistry()

    def test_register_2_part_version_lookup_with_3_part(self) -> None:
        """Registering 2-part version should be lookupable with 3-part."""
        # Register with 2-part version
        self.registry.register("researcher@1.0", "adapter_v1_0")

        # Should find it with 3-part version lookup
        entry = self.registry.get_entry("researcher@1.0.0")
        assert entry is not None

        adapter = self.registry.get("researcher@1.0.0")
        assert adapter == "adapter_v1_0"

    def test_register_3_part_version_lookup_with_2_part(self) -> None:
        """Registering 3-part version should be lookupable with 2-part."""
        # Register with 3-part version
        self.registry.register("researcher@1.0.0", "adapter_v1_0_0")

        # Should find it with 2-part version lookup
        entry = self.registry.get_entry("researcher@1.0")
        assert entry is not None

        adapter = self.registry.get("researcher@1.0")
        assert adapter == "adapter_v1_0_0"

    def test_exact_match_takes_precedence(self) -> None:
        """Exact match should take precedence over variant."""
        # Register both 2-part and 3-part (simulating multiple registrations)
        self.registry.register("researcher@1.0", "adapter_2part")
        # Re-register the 3-part (will try to create variant but exact match exists)
        self.registry.register("researcher@1.0.0", "adapter_3part")

        # Exact match should be preferred
        adapter = self.registry.get("researcher@1.0.0")
        assert adapter == "adapter_3part"

        adapter = self.registry.get("researcher@1.0")
        assert adapter == "adapter_2part"

    def test_metadata_extensions_lookup_with_variants(self) -> None:
        """Metadata extensions should be retrievable with variant versions."""
        metadata = {"custom_key": "custom_value"}
        self.registry.register(
            "researcher@1.0",
            "adapter_v1_0",
            metadata_extensions=metadata,
        )

        # Should find metadata with 3-part version
        ext = self.registry.get_metadata_extensions("researcher@1.0.0")
        assert ext["custom_key"] == "custom_value"

    def test_capabilities_lookup_with_variants(self) -> None:
        """Capabilities should be retrievable with variant versions."""
        # When registered without capabilities, should return None
        self.registry.register("researcher@1.0", "adapter_v1_0")
        caps = self.registry.get_capabilities("researcher@1.0.0")
        assert caps is None


class TestChordExecutionWithSemverVersions(unittest.TestCase):
    """Integration test for chord execution with semver compatibility."""

    def test_chord_file_with_2_part_versions(self) -> None:
        """Chord file using 2-part versions should work."""
        # This is a conceptual test showing the integration point
        # Actual chord files would be in fixtures
        registry = MockCategoryRegistry()
        
        # Simulate registering personas with 3-part versions
        registry.register("Worker@1.0.0", "worker_impl")
        registry.register("Reviewer@1.0.0", "reviewer_impl")
        
        # Chord file references them with 2-part versions
        # These lookups should succeed
        assert registry.get("Worker@1.0") == "worker_impl"
        assert registry.get("Reviewer@1.0") == "reviewer_impl"


if __name__ == "__main__":
    unittest.main()

