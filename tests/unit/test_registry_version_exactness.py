"""Tests for registry identity-version exactness (PC-2, ADR-0151).

Versions are matched EXACTLY. The former semantic-version aliasing
(``_normalize_semver`` / ``_get_version_variants``) was removed by
commission AUTHORITY-REAL-CHO-02-COMMISSION-01: 2-part and 3-part
versions are distinct identities, cross-format lookups do not resolve,
and registrations without a resolvable identity version fail closed
with :class:`RegistryIdentityVersionError`.

This module replaces ``test_semver_registry_compatibility.py``, which
encoded the removed aliasing behaviour.
"""

import unittest

import pytest

from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_errors import RegistryIdentityVersionError
from chorais.registry_entry_boundary_adapter import RegistryEntry


class MockCategoryRegistry(BaseCategoryRegistry[str, None]):
    """Mock registry for testing exact identity-version semantics."""

    category_name = "test_category"

    def _validate_capabilities(self, capabilities: None) -> None:
        pass

    def _normalize_metadata_extensions(self, metadata: dict) -> dict:
        return metadata

    def _apply_protection_defaults(
        self, *, name: str, metadata_extensions: dict, version: str | None = None
    ) -> None:
        pass

    def _enforce_registration_guards(
        self,
        *,
        name: str,
        adapter: str,
        metadata_extensions: dict,
        source: str,
        namespace: str,
        identity_version: str,
    ) -> None:
        pass

    def _validate_metadata_extensions(self, metadata: dict) -> None:
        pass

    def _build_entry(
        self,
        *,
        name: str,
        adapter: str,
        capabilities: None,
        metadata_extensions: dict,
        boundary: str,
        source: str,
        namespace: str,
        identity_version: str,
    ) -> RegistryEntry:
        return RegistryEntry(
            id=name,
            category="test_category",
            namespace=namespace,
            version=identity_version,
            adapter_config={"adapter": adapter},
            metadata_extensions=metadata_extensions,
        )

    def _diagnostic_code(self, short_code: str) -> str:
        return f"X7TEST{short_code}"


class TestExactVersionLookup(unittest.TestCase):
    """Versions match exactly: no normalisation, no alias resolution."""

    def setUp(self) -> None:
        self.registry = MockCategoryRegistry()

    def test_registered_version_is_lookupable_exactly(self) -> None:
        self.registry.register("researcher@1.0", "adapter_v1_0")

        assert self.registry.get("researcher@1.0") == "adapter_v1_0"
        assert self.registry.get_entry("researcher@1.0") is not None
        assert self.registry.get_entry("researcher@1.0").version == "1.0"

    def test_2_part_does_not_resolve_as_3_part(self) -> None:
        self.registry.register("researcher@1.0", "adapter_v1_0")

        # ``researcher@1.0.0`` is a DIFFERENT identity (fail-closed exactness).
        with pytest.raises(KeyError):
            self.registry.get("researcher@1.0.0")
        with pytest.raises(KeyError):
            self.registry.get_entry("researcher@1.0.0")

    def test_3_part_does_not_resolve_as_2_part(self) -> None:
        self.registry.register("researcher@1.0.0", "adapter_v1_0_0")

        with pytest.raises(KeyError):
            self.registry.get("researcher@1.0")
        with pytest.raises(KeyError):
            self.registry.get_entry("researcher@1.0")

    def test_distinct_versions_register_distinctly(self) -> None:
        self.registry.register("researcher@1.0", "adapter_2part")
        self.registry.register("researcher@1.0.0", "adapter_3part")

        assert self.registry.get("researcher@1.0") == "adapter_2part"
        assert self.registry.get("researcher@1.0.0") == "adapter_3part"

    def test_metadata_extensions_lookup_is_exact(self) -> None:
        self.registry.register(
            "researcher@1.0",
            "adapter_v1_0",
            metadata_extensions={"custom_key": "custom_value"},
        )

        ext = self.registry.get_metadata_extensions("researcher@1.0")
        assert ext["custom_key"] == "custom_value"
        with pytest.raises(KeyError):
            self.registry.get_metadata_extensions("researcher@1.0.0")

    def test_capabilities_lookup_is_exact(self) -> None:
        self.registry.register("researcher@1.0", "adapter_v1_0")
        assert self.registry.get_capabilities("researcher@1.0") is None
        assert self.registry.get_capabilities("researcher@1.0.0") is None


class TestFailClosedRegistration(unittest.TestCase):
    """Registrations without a resolvable identity version fail closed."""

    def setUp(self) -> None:
        self.registry = MockCategoryRegistry()

    def test_versionless_registration_raises(self) -> None:
        with pytest.raises(RegistryIdentityVersionError, match="declares no identity version"):
            self.registry.register("researcher", "adapter")

    def test_explicit_identity_version_is_declared(self) -> None:
        self.registry.register("researcher", "adapter", identity_version="1.0")
        assert self.registry.get("researcher") == "adapter"
        assert self.registry.get_entry("researcher").version == "1.0"

    def test_inconsistent_name_carried_and_declared_version_raises(self) -> None:
        with pytest.raises(RegistryIdentityVersionError, match="inconsistent"):
            self.registry.register("researcher@1.0", "adapter", identity_version="1.0.0")

    def test_empty_version_in_name_raises(self) -> None:
        with pytest.raises(RegistryIdentityVersionError):
            self.registry.register("researcher@", "adapter")


if __name__ == "__main__":
    unittest.main()
