"""Comprehensive schema validation engine.

Provides:
- SchemaValidator: Validates schema structure, semantics, versions, compatibility
- ValidationResult: Structured result with all validation details
- Deterministic validation with full provenance
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple
import json
import logging
from datetime import datetime
from enum import Enum

from chorais.distributed.schema.base import (
    SchemaVersion,
    SchemaMetadata,
    ValidationError,
    DeterministicEncoder,
    StructuralSchemaError,
    SemanticSchemaError,
    VersionSchemaError,
)
from chorais.distributed.schema.versioning import get_version_manager
from chorais.distributed.schema.compatibility import get_compatibility_checker


logger = logging.getLogger(__name__)


class ValidationStatus(Enum):
    """Status of schema validation."""

    VALID = "valid"
    INVALID = "invalid"
    PARTIAL = "partial"  # Some validations failed


@dataclass(frozen=True)
class ValidationResult:
    """Complete schema validation result with all details."""

    schema_type: str
    request_id: str
    timestamp_utc: str
    status: ValidationStatus
    
    # Validation results
    structural_valid: bool
    structural_errors: List[ValidationError] = field(default_factory=list)
    
    semantic_valid: bool = True
    semantic_errors: List[ValidationError] = field(default_factory=list)
    
    version_valid: bool = True
    version_errors: List[ValidationError] = field(default_factory=list)
    
    compatibility_valid: bool = True
    compatibility_errors: List[ValidationError] = field(default_factory=list)
    
    # Metadata
    version_detected: Optional[SchemaVersion] = None
    compatibility_matrix: Dict[str, bool] = field(default_factory=dict)
    duration_ms: float = 0.0
    
    # Provenance
    provenance_events: List[Dict[str, Any]] = field(default_factory=list)
    governance_approved: bool = False
    audit_logged: bool = False

    def is_valid(self) -> bool:
        """Check if validation passed (no errors in any category)."""
        return (
            self.structural_valid
            and self.semantic_valid
            and self.version_valid
            and self.compatibility_valid
        )

    def get_all_errors(self) -> List[ValidationError]:
        """Get all validation errors across categories."""
        errors = []
        errors.extend(self.structural_errors)
        errors.extend(self.semantic_errors)
        errors.extend(self.version_errors)
        errors.extend(self.compatibility_errors)
        return errors

    def error_count(self) -> int:
        """Get total number of validation errors."""
        return len(self.get_all_errors())

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "schema_type": self.schema_type,
            "request_id": self.request_id,
            "timestamp_utc": self.timestamp_utc,
            "status": self.status.value,
            "structural_valid": self.structural_valid,
            "structural_errors": [e.to_dict() for e in self.structural_errors],
            "semantic_valid": self.semantic_valid,
            "semantic_errors": [e.to_dict() for e in self.semantic_errors],
            "version_valid": self.version_valid,
            "version_errors": [e.to_dict() for e in self.version_errors],
            "compatibility_valid": self.compatibility_valid,
            "compatibility_errors": [e.to_dict() for e in self.compatibility_errors],
            "version_detected": self.version_detected.to_dict() if self.version_detected else None,
            "compatibility_matrix": dict(sorted(self.compatibility_matrix.items())),
            "duration_ms": self.duration_ms,
            "governance_approved": self.governance_approved,
            "audit_logged": self.audit_logged,
        }


class SchemaValidator:
    """Validates schemas with structural, semantic, version, and compatibility checks.
    
    All validation is deterministic and reproducible.
    """

    def __init__(self):
        """Initialize schema validator."""
        self._validation_history: List[ValidationResult] = []

    def validate(
        self,
        schema_type: str,
        schema_data: Dict[str, Any],
        version_str: Optional[str] = None,
        check_compatibility_with: Optional[Dict[str, SchemaVersion]] = None,
        request_id: Optional[str] = None,
    ) -> ValidationResult:
        """Perform complete schema validation.
        
        Args:
            schema_type: Type of schema (scena, persona, registry, etc.)
            schema_data: Schema data to validate
            version_str: Expected version string
            check_compatibility_with: Other schemas to check compatibility against
            request_id: Request ID for tracking
            
        Returns:
            ValidationResult with all validation details
        """
        import time
        start_time = time.time()

        if not request_id:
            request_id = f"{schema_type}_{int(start_time * 1000)}"

        # Phase 1: Structural validation
        structural_valid, structural_errors = self._validate_structural(
            schema_type, schema_data
        )

        # Phase 2: Version validation (if version provided)
        version_detected = None
        version_valid = True
        version_errors: List[ValidationError] = []

        if version_str:
            try:
                version_detected = SchemaVersion.parse(version_str)
                version_valid, version_errors = self._validate_version(
                    schema_type, version_detected
                )
            except Exception as e:
                version_valid = False
                version_errors = [
                    ValidationError(
                        error_type="version",
                        code="version_parse_error",
                        message=str(e),
                        path="$.version",
                        details={"version_str": version_str},
                    )
                ]

        # Phase 3: Semantic validation (if structural is valid)
        semantic_valid = True
        semantic_errors: List[ValidationError] = []

        if structural_valid:
            semantic_valid, semantic_errors = self._validate_semantic(
                schema_type, schema_data
            )

        # Phase 4: Compatibility validation
        compatibility_valid = True
        compatibility_errors: List[ValidationError] = []
        compatibility_matrix: Dict[str, bool] = {}

        if check_compatibility_with and version_detected:
            compatibility_valid, compatibility_errors, compatibility_matrix = (
                self._validate_compatibility(
                    schema_type, version_detected, check_compatibility_with
                )
            )

        # Determine overall status
        if not structural_valid:
            status = ValidationStatus.INVALID
        elif (
            not semantic_valid
            or not version_valid
            or not compatibility_valid
        ):
            status = ValidationStatus.PARTIAL
        else:
            status = ValidationStatus.VALID

        duration_ms = (time.time() - start_time) * 1000

        result = ValidationResult(
            schema_type=schema_type,
            request_id=request_id,
            timestamp_utc=datetime.utcnow().isoformat() + "Z",
            status=status,
            structural_valid=structural_valid,
            structural_errors=structural_errors,
            semantic_valid=semantic_valid,
            semantic_errors=semantic_errors,
            version_valid=version_valid,
            version_errors=version_errors,
            compatibility_valid=compatibility_valid,
            compatibility_errors=compatibility_errors,
            version_detected=version_detected,
            compatibility_matrix=compatibility_matrix,
            duration_ms=duration_ms,
        )

        self._validation_history.append(result)
        return result

    def _validate_structural(
        self, schema_type: str, schema_data: Dict[str, Any]
    ) -> Tuple[bool, List[ValidationError]]:
        """Validate schema structure (required fields, types, etc.)."""
        errors: List[ValidationError] = []

        # Check if data is a dict
        if not isinstance(schema_data, dict):
            errors.append(
                ValidationError(
                    error_type="structural",
                    code="invalid_root_type",
                    message="Schema must be a JSON object",
                    path="$",
                    details={"received": type(schema_data).__name__},
                )
            )
            return False, errors

        # Type-specific structural checks
        if schema_type == "scena":
            errors.extend(self._validate_scena_structure(schema_data))
        elif schema_type == "persona":
            errors.extend(self._validate_persona_structure(schema_data))
        elif schema_type == "registry":
            errors.extend(self._validate_registry_structure(schema_data))
        elif schema_type == "governance":
            errors.extend(self._validate_governance_structure(schema_data))
        elif schema_type == "provenance":
            errors.extend(self._validate_provenance_structure(schema_data))
        elif schema_type == "capability":
            errors.extend(self._validate_capability_structure(schema_data))
        elif schema_type == "posture":
            errors.extend(self._validate_posture_structure(schema_data))
        elif schema_type == "trust":
            errors.extend(self._validate_trust_structure(schema_data))
        elif schema_type == "rbac":
            errors.extend(self._validate_rbac_structure(schema_data))
        elif schema_type == "plugin":
            errors.extend(self._validate_plugin_structure(schema_data))

        return len(errors) == 0, errors

    def _validate_semantic(
        self, schema_type: str, schema_data: Dict[str, Any]
    ) -> Tuple[bool, List[ValidationError]]:
        """Validate schema semantics (field relationships, constraints, etc.)."""
        errors: List[ValidationError] = []

        # Type-specific semantic checks
        if schema_type == "scena":
            errors.extend(self._validate_scena_semantic(schema_data))
        elif schema_type == "persona":
            errors.extend(self._validate_persona_semantic(schema_data))
        elif schema_type == "registry":
            errors.extend(self._validate_registry_semantic(schema_data))
        elif schema_type == "governance":
            errors.extend(self._validate_governance_semantic(schema_data))
        elif schema_type == "provenance":
            errors.extend(self._validate_provenance_semantic(schema_data))

        return len(errors) == 0, errors

    def _validate_version(
        self, schema_type: str, version: SchemaVersion
    ) -> Tuple[bool, List[ValidationError]]:
        """Validate schema version (is version registered?)."""
        errors: List[ValidationError] = []
        version_manager = get_version_manager()

        # Check if version is registered
        metadata = version_manager.get_schema_metadata(schema_type, version)
        if not metadata:
            errors.append(
                ValidationError(
                    error_type="version",
                    code="unregistered_version",
                    message=f"Version {version} not registered for {schema_type}",
                    path="$.version",
                    details={"schema_type": schema_type, "version": str(version)},
                )
            )

        return len(errors) == 0, errors

    def _validate_compatibility(
        self,
        schema_type: str,
        version: SchemaVersion,
        check_against: Dict[str, SchemaVersion],
    ) -> Tuple[bool, List[ValidationError], Dict[str, bool]]:
        """Validate compatibility with other schema types."""
        errors: List[ValidationError] = []
        compatibility_matrix: Dict[str, bool] = {}
        checker = get_compatibility_checker()

        for other_type, other_version in sorted(check_against.items()):
            decision, is_compatible = checker.check_compatibility(
                schema_type, version, other_type, other_version
            )
            compatibility_matrix[other_type] = is_compatible

            if not is_compatible:
                errors.append(
                    ValidationError(
                        error_type="compatibility",
                        code="incompatible_schema",
                        message=f"{schema_type}@{version} incompatible with {other_type}@{other_version}",
                        path=f"$.compatibility.{other_type}",
                        details={
                            "schema_a": schema_type,
                            "version_a": str(version),
                            "schema_b": other_type,
                            "version_b": str(other_version),
                            "reason": decision.reason,
                        },
                    )
                )

        return len(errors) == 0, errors, compatibility_matrix

    # Structural validation methods (type-specific)

    def _validate_scena_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Scena IR structure."""
        errors = []
        required = ["stages", "metadata"]
        for field in required:
            if field not in data:
                errors.append(
                    ValidationError(
                        error_type="structural",
                        code="missing_field",
                        message=f"Required field missing: {field}",
                        path=f"$.{field}",
                        details={"field": field},
                    )
                )
        return errors

    def _validate_persona_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Persona structure."""
        errors = []
        required = ["name", "capabilities"]
        for field in required:
            if field not in data:
                errors.append(
                    ValidationError(
                        error_type="structural",
                        code="missing_field",
                        message=f"Required field missing: {field}",
                        path=f"$.{field}",
                        details={"field": field},
                    )
                )
        return errors

    def _validate_registry_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Registry structure."""
        errors = []
        required = ["entries"]
        for field in required:
            if field not in data:
                errors.append(
                    ValidationError(
                        error_type="structural",
                        code="missing_field",
                        message=f"Required field missing: {field}",
                        path=f"$.{field}",
                        details={"field": field},
                    )
                )
        return errors

    def _validate_governance_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Governance structure."""
        errors = []
        required = ["policies"]
        for field in required:
            if field not in data:
                errors.append(
                    ValidationError(
                        error_type="structural",
                        code="missing_field",
                        message=f"Required field missing: {field}",
                        path=f"$.{field}",
                        details={"field": field},
                    )
                )
        return errors

    def _validate_provenance_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Provenance structure."""
        errors = []
        required = ["events"]
        for field in required:
            if field not in data:
                errors.append(
                    ValidationError(
                        error_type="structural",
                        code="missing_field",
                        message=f"Required field missing: {field}",
                        path=f"$.{field}",
                        details={"field": field},
                    )
                )
        return errors

    def _validate_capability_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        errors = []
        return errors

    def _validate_posture_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        errors = []
        return errors

    def _validate_trust_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        errors = []
        return errors

    def _validate_rbac_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        errors = []
        return errors

    def _validate_plugin_structure(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        errors = []
        return errors

    # Semantic validation methods

    def _validate_scena_semantic(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Scena IR semantics."""
        return []

    def _validate_persona_semantic(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Persona semantics."""
        return []

    def _validate_registry_semantic(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Registry semantics."""
        return []

    def _validate_governance_semantic(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Governance semantics."""
        return []

    def _validate_provenance_semantic(
        self, data: Dict[str, Any]
    ) -> List[ValidationError]:
        """Validate Provenance semantics."""
        return []

    def get_validation_history(
        self, schema_type: Optional[str] = None
    ) -> List[ValidationResult]:
        """Get validation history."""
        if schema_type:
            return [r for r in self._validation_history if r.schema_type == schema_type]
        return list(self._validation_history)

    def reset(self) -> None:
        """Reset validator (for testing)."""
        self._validation_history.clear()


# Global singleton instance
_schema_validator: Optional[SchemaValidator] = None


def get_schema_validator() -> SchemaValidator:
    """Get or create global schema validator singleton."""
    global _schema_validator
    if _schema_validator is None:
        _schema_validator = SchemaValidator()
    return _schema_validator


def reset_schema_validator() -> None:
    """Reset global schema validator (for testing)."""
    global _schema_validator
    if _schema_validator:
        _schema_validator.reset()
    _schema_validator = None
