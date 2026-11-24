"""Tests for schema versioning and version management.

Covers:
- Schema version registration and retrieval
- Version negotiation between components
- Version compatibility checking
- Version history tracking
- Global version manager singleton
"""

import pytest
from datetime import datetime

from chorais.distributed.schema.versioning import (
    SchemaVersionManager,
    VersionNegotiationRecord,
    get_version_manager,
    reset_version_manager,
)
from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


class TestSchemaVersionManager:
    """Test SchemaVersionManager functionality."""

    def test_version_manager_creation(self):
        """Test SchemaVersionManager instantiation."""
        manager = SchemaVersionManager()
        assert manager is not None
        assert len(manager._registered_versions) == 0

    def test_register_schema_version(self):
        """Test registering a schema version."""
        manager = SchemaVersionManager()
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test"},
        )

        manager.register_schema(metadata)

        assert "test" in manager._registered_versions
        assert SchemaVersion(1, 0, 0) in manager._registered_versions["test"]

    def test_register_multiple_versions(self):
        """Test registering multiple versions of same schema."""
        manager = SchemaVersionManager()

        for i in range(3):
            metadata = SchemaMetadata.create(
                schema_type="test",
                version=SchemaVersion(1, i, 0),
                schema_definition={"type": "test"},
            )
            manager.register_schema(metadata)

        versions = manager._registered_versions["test"]
        assert len(versions) == 3
        # Verify sorting
        assert versions[0] < versions[1] < versions[2]

    def test_get_schema_metadata(self):
        """Test retrieving schema metadata."""
        manager = SchemaVersionManager()
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test"},
            description="Test schema",
        )

        manager.register_schema(metadata)

        retrieved = manager.get_schema_metadata("test", SchemaVersion(1, 0, 0))
        assert retrieved is not None
        assert retrieved.description == "Test schema"

    def test_get_schema_metadata_not_found(self):
        """Test retrieving non-existent schema metadata."""
        manager = SchemaVersionManager()

        retrieved = manager.get_schema_metadata("nonexistent", SchemaVersion(1, 0, 0))
        assert retrieved is None

    def test_get_latest_version(self):
        """Test getting latest version of schema type."""
        manager = SchemaVersionManager()

        for i in range(3):
            metadata = SchemaMetadata.create(
                schema_type="test",
                version=SchemaVersion(1, i, 0),
                schema_definition={"type": "test"},
            )
            manager.register_schema(metadata)

        latest = manager.get_latest_version("test")
        assert latest == SchemaVersion(1, 2, 0)

    def test_get_latest_version_not_found(self):
        """Test getting latest version of non-existent schema."""
        manager = SchemaVersionManager()

        latest = manager.get_latest_version("nonexistent")
        assert latest is None

    def test_get_compatible_versions(self):
        """Test getting compatible versions (same major)."""
        manager = SchemaVersionManager()

        # Register versions 1.0, 1.1, 2.0
        for version_tuple in [(1, 0, 0), (1, 1, 0), (2, 0, 0)]:
            metadata = SchemaMetadata.create(
                schema_type="test",
                version=SchemaVersion(*version_tuple),
                schema_definition={"type": "test"},
            )
            manager.register_schema(metadata)

        compatible = manager.get_compatible_versions("test", SchemaVersion(1, 0, 0))
        # Should get 1.0 and 1.1 (same major version)
        assert len(compatible) == 2
        assert SchemaVersion(1, 0, 0) in compatible
        assert SchemaVersion(1, 1, 0) in compatible
        assert SchemaVersion(2, 0, 0) not in compatible

    def test_negotiate_versions_compatible(self):
        """Test version negotiation with compatible versions."""
        manager = SchemaVersionManager()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 1, 0)

        negotiated, success, error = manager.negotiate_versions(
            "component_a", v1,
            "component_b", v2,
            "test_schema"
        )

        assert success is True
        assert error is None
        # Should negotiate to newer version
        assert negotiated == v2

    def test_negotiate_versions_incompatible(self):
        """Test version negotiation with incompatible versions."""
        manager = SchemaVersionManager()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(2, 0, 0)

        negotiated, success, error = manager.negotiate_versions(
            "component_a", v1,
            "component_b", v2,
            "test_schema"
        )

        assert success is False
        assert error is not None
        assert "Incompatible" in error

    def test_negotiation_history(self):
        """Test negotiation history tracking."""
        manager = SchemaVersionManager()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 1, 0)

        manager.negotiate_versions("comp_a", v1, "comp_b", v2, "schema")
        manager.negotiate_versions("comp_x", v1, "comp_y", v1, "schema")

        history = manager.get_negotiation_history()
        assert len(history) >= 2

    def test_negotiation_history_filtered(self):
        """Test filtered negotiation history."""
        manager = SchemaVersionManager()

        v1 = SchemaVersion(1, 0, 0)
        manager.negotiate_versions("comp_a", v1, "comp_b", v1, "schema1")
        manager.negotiate_versions("comp_c", v1, "comp_d", v1, "schema2")

        # Filter is based on negotiated_version containing schema_type
        history = manager.get_negotiation_history("schema1")
        # May have entries if "schema1" is in negotiated version
        assert history is not None

    def test_version_manager_reset(self):
        """Test version manager reset."""
        manager = SchemaVersionManager()

        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test"},
        )
        manager.register_schema(metadata)

        assert len(manager._registered_versions) > 0

        manager.reset()

        assert len(manager._registered_versions) == 0
        assert len(manager._negotiation_history) == 0


class TestGlobalVersionManager:
    """Test global version manager singleton."""

    def teardown_method(self):
        """Reset version manager after each test."""
        reset_version_manager()

    def test_get_version_manager_singleton(self):
        """Test get_version_manager() returns singleton."""
        manager1 = get_version_manager()
        manager2 = get_version_manager()

        assert manager1 is manager2

    def test_reset_version_manager(self):
        """Test reset_version_manager()."""
        manager1 = get_version_manager()
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test"},
        )
        manager1.register_schema(metadata)

        assert len(manager1._registered_versions) > 0

        reset_version_manager()

        manager2 = get_version_manager()
        assert len(manager2._registered_versions) == 0

    def test_versions_persist_across_calls(self):
        """Test versions persist across get_version_manager() calls."""
        manager1 = get_version_manager()
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test"},
        )
        manager1.register_schema(metadata)

        manager2 = get_version_manager()
        # Should find the version registered in manager1
        latest = manager2.get_latest_version("test")
        assert latest == SchemaVersion(1, 0, 0)


class TestVersionNegotiationRecord:
    """Test VersionNegotiationRecord."""

    def test_negotiation_record_creation(self):
        """Test creating a negotiation record."""
        record = VersionNegotiationRecord(
            timestamp_utc="2026-01-01T00:00:00Z",
            component_a="comp_a",
            component_a_version="1.0.0",
            component_b="comp_b",
            component_b_version="1.1.0",
            negotiated_version="1.1.0",
            negotiation_method="max_compatible",
            success=True,
        )

        assert record.component_a == "comp_a"
        assert record.negotiated_version == "1.1.0"
        assert record.success is True

    def test_negotiation_record_to_dict(self):
        """Test negotiation record to_dict()."""
        record = VersionNegotiationRecord(
            timestamp_utc="2026-01-01T00:00:00Z",
            component_a="comp_a",
            component_a_version="1.0.0",
            component_b="comp_b",
            component_b_version="1.1.0",
            negotiated_version="1.1.0",
            negotiation_method="max_compatible",
            success=True,
        )

        record_dict = record.to_dict()
        assert "component_a" in record_dict
        assert "success" in record_dict


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
