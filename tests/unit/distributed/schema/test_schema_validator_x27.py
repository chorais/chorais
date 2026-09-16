"""Tests for SchemaValidator.

Covers:
- Structural validation
- Semantic validation
- Version validation
- Compatibility validation
- Deterministic error reporting
- Global singleton management
"""

import pytest
from datetime import datetime

from chorais.distributed.schema.validator import (
    get_schema_validator,
    reset_schema_validator,
    SchemaValidator,
    ValidationResult,
    ValidationStatus,
)
from chorais.distributed.schema.base import SchemaVersion


class TestSchemaValidator:
    """Test SchemaValidator functionality."""

    def teardown_method(self):
        """Reset validator after each test."""
        reset_schema_validator()

    def test_validator_creation(self):
        """Test SchemaValidator instantiation."""
        validator = SchemaValidator()
        assert validator is not None
        assert validator._validation_history is not None

    def test_validate_empty_schema(self):
        """Test validation of empty schema."""
        validator = SchemaValidator()
        result = validator.validate(
            schema_type="test",
            schema_data={},
        )

        assert result.schema_type == "test"
        assert result.request_id is not None
        assert result.timestamp_utc is not None

    def test_validate_scena_schema_valid(self):
        """Test validation of valid Scena schema."""
        validator = SchemaValidator()
        schema_data = {
            "stages": [
                {"id": "stage1", "type": "control", "inputs": ["a"], "outputs": ["b"]}
            ],
            "metadata": {"version": "1.0"},
        }

        result = validator.validate(
            schema_type="scena",
            schema_data=schema_data,
        )

        assert result.structural_valid is True
        assert len(result.structural_errors) == 0

    def test_validate_scena_schema_missing_required(self):
        """Test validation of Scena schema missing required fields."""
        validator = SchemaValidator()
        schema_data = {"metadata": {"version": "1.0"}}  # Missing 'stages'

        result = validator.validate(
            schema_type="scena",
            schema_data=schema_data,
        )

        assert result.structural_valid is False
        assert len(result.structural_errors) > 0
        assert any(e.code == "missing_field" for e in result.structural_errors)

    def test_validate_persona_schema_valid(self):
        """Test validation of valid Persona schema."""
        validator = SchemaValidator()
        schema_data = {
            "name": "TestPersona",
            "capabilities": [{"name": "cap1", "version": "1.0"}],
        }

        result = validator.validate(
            schema_type="persona",
            schema_data=schema_data,
        )

        assert result.structural_valid is True

    def test_validate_persona_schema_invalid(self):
        """Test validation of invalid Persona schema."""
        validator = SchemaValidator()
        schema_data = {"name": "TestPersona"}  # Missing 'capabilities'

        result = validator.validate(
            schema_type="persona",
            schema_data=schema_data,
        )

        assert result.structural_valid is False

    def test_validate_registry_schema_valid(self):
        """Test validation of valid Registry schema."""
        validator = SchemaValidator()
        schema_data = {
            "entries": [{"id": "entry1", "type": "metadata", "content": {}}],
        }

        result = validator.validate(
            schema_type="registry",
            schema_data=schema_data,
        )

        assert result.structural_valid is True

    def test_validate_governance_schema_valid(self):
        """Test validation of valid Governance schema."""
        validator = SchemaValidator()
        schema_data = {
            "policies": [{"id": "policy1", "type": "rbac", "rules": []}],
        }

        result = validator.validate(
            schema_type="governance",
            schema_data=schema_data,
        )

        assert result.structural_valid is True

    def test_validate_provenance_schema_valid(self):
        """Test validation of valid Provenance schema."""
        validator = SchemaValidator()
        schema_data = {
            "events": [{"id": "evt1", "type": "created", "timestamp": "2026-01-01T00:00:00Z"}],
        }

        result = validator.validate(
            schema_type="provenance",
            schema_data=schema_data,
        )

        assert result.structural_valid is True

    def test_validate_with_version(self):
        """Test validation with version specification."""
        validator = SchemaValidator()
        schema_data = {"stages": [], "metadata": {}}

        result = validator.validate(
            schema_type="scena",
            schema_data=schema_data,
            version_str="1.0.0",
        )

        assert result.version_detected is not None
        assert result.version_detected.major == 1

    def test_validate_with_invalid_version_format(self):
        """Test validation with invalid version string."""
        validator = SchemaValidator()
        schema_data = {"stages": [], "metadata": {}}

        result = validator.validate(
            schema_type="scena",
            schema_data=schema_data,
            version_str="invalid_version",
        )

        assert result.version_valid is False
        assert len(result.version_errors) > 0

    def test_validation_result_is_valid(self):
        """Test ValidationResult.is_valid()."""
        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.VALID,
            structural_valid=True,
        )

        assert result.is_valid() is True

    def test_validation_result_not_valid(self):
        """Test ValidationResult.is_valid() with errors."""
        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.INVALID,
            structural_valid=False,
        )

        assert result.is_valid() is False

    def test_validation_result_error_count(self):
        """Test ValidationResult.error_count()."""
        from chorais.distributed.schema.base import ValidationError

        error1 = ValidationError(
            error_type="structural",
            code="error1",
            message="msg1",
            path="$",
            details={},
        )

        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.INVALID,
            structural_valid=False,
            structural_errors=[error1],
        )

        assert result.error_count() == 1

    def test_validation_history(self):
        """Test validation history tracking."""
        validator = SchemaValidator()

        result1 = validator.validate(
            schema_type="scena",
            schema_data={"stages": [], "metadata": {}},
        )

        result2 = validator.validate(
            schema_type="persona",
            schema_data={"name": "test", "capabilities": []},
        )

        history = validator.get_validation_history()
        assert len(history) >= 2

        scena_history = validator.get_validation_history("scena")
        assert any(r.schema_type == "scena" for r in scena_history)

    def test_validator_reset(self):
        """Test validator reset."""
        validator = SchemaValidator()
        validator.validate(
            schema_type="test",
            schema_data={},
        )

        assert len(validator._validation_history) > 0
        validator.reset()
        assert len(validator._validation_history) == 0


class TestGlobalValidatorSingleton:
    """Test global SchemaValidator singleton."""

    def teardown_method(self):
        """Reset validator after each test."""
        reset_schema_validator()

    def test_get_schema_validator_singleton(self):
        """Test get_schema_validator() returns singleton."""
        validator1 = get_schema_validator()
        validator2 = get_schema_validator()

        assert validator1 is validator2

    def test_reset_schema_validator(self):
        """Test reset_schema_validator() clears singleton."""
        validator1 = get_schema_validator()
        validator1.validate(schema_type="test", schema_data={})

        assert len(validator1._validation_history) > 0

        reset_schema_validator()

        validator2 = get_schema_validator()
        assert len(validator2._validation_history) == 0

    def test_validators_isolated_after_reset(self):
        """Test validators are isolated after reset."""
        validator1 = get_schema_validator()
        validator1.validate(schema_type="test", schema_data={})

        reset_schema_validator()

        validator2 = get_schema_validator()
        # validator2 should have no history from validator1
        assert len(validator2._validation_history) == 0


class TestValidationStatus:
    """Test ValidationStatus enum."""

    def test_validation_status_valid(self):
        """Test VALID status."""
        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.VALID,
            structural_valid=True,
        )

        assert result.status == ValidationStatus.VALID

    def test_validation_status_invalid(self):
        """Test INVALID status."""
        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.INVALID,
            structural_valid=False,
        )

        assert result.status == ValidationStatus.INVALID

    def test_validation_status_partial(self):
        """Test PARTIAL status."""
        result = ValidationResult(
            schema_type="test",
            request_id="req1",
            timestamp_utc="2026-01-01T00:00:00Z",
            status=ValidationStatus.PARTIAL,
            structural_valid=True,
            semantic_valid=False,
        )

        assert result.status == ValidationStatus.PARTIAL


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
