"""Tests for base schema classes and utilities.

Covers:
- SchemaError and error types
- SchemaVersion parsing and compatibility
- SchemaMetadata creation and integrity hashing
- DeterministicEncoder for reproducible JSON
"""

import pytest
import json
import hashlib
from datetime import datetime

from chorais.distributed.schema.base import (
    SchemaError,
    StructuralSchemaError,
    SemanticSchemaError,
    VersionSchemaError,
    CompatibilitySchemaError,
    SchemaVersion,
    SchemaMetadata,
    ValidationError,
    DeterministicEncoder,
)


class TestSchemaError:
    """Test SchemaError exception hierarchy."""

    def test_schema_error_creation(self):
        """Test SchemaError creation."""
        error = SchemaError(
            code="test_error",
            message="This is a test error",
            details={"key": "value"},
        )
        assert error.code == "test_error"
        assert error.message == "This is a test error"
        assert error.details == {"key": "value"}

    def test_schema_error_to_dict(self):
        """Test SchemaError to_dict()."""
        error = SchemaError(
            code="test_code",
            message="test message",
            details={"a": 1, "b": 2},
        )
        error_dict = error.to_dict()
        assert error_dict["code"] == "test_code"
        assert error_dict["message"] == "test message"
        assert error_dict["details"] == {"a": 1, "b": 2}

    def test_structural_schema_error(self):
        """Test StructuralSchemaError."""
        error = StructuralSchemaError(
            code="missing_field",
            message="Field 'name' is required",
        )
        assert isinstance(error, SchemaError)
        assert error.code == "missing_field"

    def test_semantic_schema_error(self):
        """Test SemanticSchemaError."""
        error = SemanticSchemaError(
            code="invalid_constraint",
            message="Constraint violated",
        )
        assert isinstance(error, SchemaError)

    def test_version_schema_error(self):
        """Test VersionSchemaError."""
        error = VersionSchemaError(
            code="bad_version",
            message="Invalid version",
        )
        assert isinstance(error, SchemaError)


class TestSchemaVersion:
    """Test SchemaVersion parsing and operations."""

    def test_schema_version_creation(self):
        """Test SchemaVersion creation."""
        version = SchemaVersion(major=1, minor=2, patch=3)
        assert version.major == 1
        assert version.minor == 2
        assert version.patch == 3

    def test_schema_version_string(self):
        """Test SchemaVersion __str__()."""
        version = SchemaVersion(major=1, minor=2, patch=3)
        assert str(version) == "1.2.3"

    def test_schema_version_parse_valid(self):
        """Test SchemaVersion.parse() with valid versions."""
        v1 = SchemaVersion.parse("1.2.3")
        assert v1 == SchemaVersion(major=1, minor=2, patch=3)

        v2 = SchemaVersion.parse("v1.0.0")
        assert v2 == SchemaVersion(major=1, minor=0, patch=0)

        v3 = SchemaVersion.parse("10.20.30")
        assert v3 == SchemaVersion(major=10, minor=20, patch=30)

    def test_schema_version_parse_invalid(self):
        """Test SchemaVersion.parse() with invalid versions."""
        with pytest.raises(VersionSchemaError):
            SchemaVersion.parse("1.2")

        with pytest.raises(VersionSchemaError):
            SchemaVersion.parse("1.2.3.4")

        with pytest.raises(VersionSchemaError):
            SchemaVersion.parse("invalid")

    def test_schema_version_compatibility(self):
        """Test SchemaVersion compatibility checking."""
        v1 = SchemaVersion(major=1, minor=0, patch=0)
        v1_1 = SchemaVersion(major=1, minor=1, patch=0)
        v2 = SchemaVersion(major=2, minor=0, patch=0)

        assert v1.is_compatible_with(v1_1)  # Same major
        assert v1_1.is_compatible_with(v1)  # Same major
        assert not v1.is_compatible_with(v2)  # Different major

    def test_schema_version_ordering(self):
        """Test SchemaVersion newer-than checking."""
        v1 = SchemaVersion(major=1, minor=0, patch=0)
        v1_1 = SchemaVersion(major=1, minor=1, patch=0)
        v1_1_1 = SchemaVersion(major=1, minor=1, patch=1)

        assert v1_1.is_newer_than(v1)
        assert v1_1_1.is_newer_than(v1_1)
        assert not v1.is_newer_than(v1_1)

    def test_schema_version_to_dict(self):
        """Test SchemaVersion to_dict()."""
        version = SchemaVersion(major=1, minor=2, patch=3)
        version_dict = version.to_dict()
        assert version_dict == {"major": 1, "minor": 2, "patch": 3}

    def test_schema_version_frozen(self):
        """Test SchemaVersion is immutable."""
        version = SchemaVersion(major=1, minor=0, patch=0)
        with pytest.raises(Exception):  # dataclass frozen
            version.major = 2


class TestSchemaMetadata:
    """Test SchemaMetadata creation and operations."""

    def test_schema_metadata_creation(self):
        """Test SchemaMetadata.create()."""
        schema_def = {"type": "test", "fields": ["a", "b"]}
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition=schema_def,
            description="Test schema",
            governance_approved=True,
        )

        assert metadata.schema_type == "test"
        assert metadata.version == SchemaVersion(1, 0, 0)
        assert metadata.description == "Test schema"
        assert metadata.governance_approved is True

    def test_schema_metadata_integrity_hash(self):
        """Test SchemaMetadata integrity hashing is deterministic."""
        schema_def = {"type": "test", "fields": ["a", "b"]}

        metadata1 = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition=schema_def,
            description="Test",
        )

        metadata2 = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition=schema_def,
            description="Test",
        )

        # Same definition should produce same hash
        assert metadata1.integrity_hash == metadata2.integrity_hash

    def test_schema_metadata_different_hash(self):
        """Test SchemaMetadata produces different hashes for different defs."""
        metadata1 = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test", "fields": ["a"]},
            description="Test",
        )

        metadata2 = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 0, 0),
            schema_definition={"type": "test", "fields": ["b"]},
            description="Test",
        )

        assert metadata1.integrity_hash != metadata2.integrity_hash

    def test_schema_metadata_to_dict(self):
        """Test SchemaMetadata to_dict()."""
        metadata = SchemaMetadata.create(
            schema_type="test",
            version=SchemaVersion(1, 2, 3),
            schema_definition={"type": "test"},
            compatibility_matrix={"other": "1.0.0"},
            description="Test",
            governance_approved=False,
        )

        metadata_dict = metadata.to_dict()
        assert metadata_dict["schema_type"] == "test"
        assert metadata_dict["version"] == {"major": 1, "minor": 2, "patch": 3}
        assert metadata_dict["governance_approved"] is False
        assert "compatibility_matrix" in metadata_dict


class TestValidationError:
    """Test ValidationError class."""

    def test_validation_error_creation(self):
        """Test ValidationError creation."""
        error = ValidationError(
            error_type="structural",
            code="missing_field",
            message="Field 'name' required",
            path="$.fields.name",
            details={"field": "name"},
        )

        assert error.error_type == "structural"
        assert error.code == "missing_field"
        assert error.path == "$.fields.name"

    def test_validation_error_to_dict(self):
        """Test ValidationError to_dict()."""
        error = ValidationError(
            error_type="semantic",
            code="invalid_constraint",
            message="Value out of range",
            path="$.age",
            details={"min": 0, "max": 120, "value": 150},
        )

        error_dict = error.to_dict()
        assert error_dict["error_type"] == "semantic"
        assert error_dict["code"] == "invalid_constraint"
        assert error_dict["details"]["value"] == 150


class TestDeterministicEncoder:
    """Test DeterministicEncoder for reproducible JSON."""

    def test_deterministic_encoder_sorts_keys(self):
        """Test DeterministicEncoder sorts keys."""
        data = {"z": 1, "a": 2, "m": 3}
        encoder = DeterministicEncoder()

        result1 = json.dumps(data, cls=DeterministicEncoder, sort_keys=True)
        result2 = json.dumps(data, cls=DeterministicEncoder, sort_keys=True)

        assert result1 == result2
        assert result1.index("a") < result1.index("m") < result1.index("z")

    def test_deterministic_encoder_nested_dicts(self):
        """Test DeterministicEncoder with nested dicts."""
        data = {"z": {"c": 1, "a": 2}, "a": {"y": 3, "x": 4}}
        result = json.dumps(data, cls=DeterministicEncoder, sort_keys=True)

        # Verify sorted output
        assert result.count('"a"') > 0
        # Should be fully reproducible
        result2 = json.dumps(data, cls=DeterministicEncoder, sort_keys=True)
        assert result == result2

    def test_deterministic_encoder_reproducible_hash(self):
        """Test that DeterministicEncoder produces reproducible hashes."""
        data = {"z": 1, "a": 2, "m": 3}

        hash1 = hashlib.sha256(
            json.dumps(data, cls=DeterministicEncoder, sort_keys=True).encode()
        ).hexdigest()
        hash2 = hashlib.sha256(
            json.dumps(data, cls=DeterministicEncoder, sort_keys=True).encode()
        ).hexdigest()

        assert hash1 == hash2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
