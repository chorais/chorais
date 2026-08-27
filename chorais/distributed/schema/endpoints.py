"""Schema validation endpoints.

Provides:
- GET /api/distributed/schema: List all schema versions and compatibility
- POST /api/distributed/schema/validate: Comprehensive validation
- GET /api/distributed/schema/provenance: Schema provenance chain
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

from chorais.distributed.schema.validator import (
    get_schema_validator,
    ValidationResult,
    ValidationStatus,
)
from chorais.distributed.schema.versioning import get_version_manager
from chorais.distributed.schema.compatibility import (
    get_compatibility_checker,
    CompatibilityLevel,
)
from chorais.distributed.schema.base import SchemaVersion


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/distributed/schema", tags=["schema"])


# Request/Response Models
class SchemaVersionInfo(BaseModel):
    """Information about a schema version."""

    schema_type: str
    version: str
    timestamp_utc: str
    description: str
    governance_approved: bool


class SchemaValidateRequest(BaseModel):
    """Request to validate schema."""

    schema_type: str
    schema_data: Dict[str, Any]
    version: Optional[str] = None
    check_compatibility_with: Optional[Dict[str, str]] = None


class ValidationErrorResponse(BaseModel):
    """Single validation error."""

    error_type: str
    code: str
    message: str
    path: str
    details: Dict[str, Any]


class SchemaValidateResponse(BaseModel):
    """Response from schema validation."""

    request_id: str
    timestamp_utc: str
    status: str
    valid: bool
    error_count: int
    structural_valid: bool
    structural_errors: List[ValidationErrorResponse]
    semantic_valid: bool
    semantic_errors: List[ValidationErrorResponse]
    version_valid: bool
    version_errors: List[ValidationErrorResponse]
    compatibility_valid: bool
    compatibility_errors: List[ValidationErrorResponse]
    version_detected: Optional[Dict[str, int]]
    compatibility_matrix: Dict[str, bool]
    duration_ms: float


class CompatibilityMatrixEntry(BaseModel):
    """Entry in compatibility matrix."""

    schema_a: str
    schema_b: str
    level: str
    compatible: bool


class SchemaEndpointResponse(BaseModel):
    """Response from /api/distributed/schema."""

    schemas: List[SchemaVersionInfo]
    compatibility_matrix: List[CompatibilityMatrixEntry]
    total_schemas: int
    total_compatibility_pairs: int


class ProvenanceEvent(BaseModel):
    """Provenance event."""

    timestamp_utc: str
    event_type: str
    schema_type: str
    version: str
    actor: str
    details: Dict[str, Any]


class ProvenanceResponse(BaseModel):
    """Response from /api/distributed/schema/provenance."""

    request_id: str
    timestamp_utc: str
    schema_type: str
    event_count: int
    events: List[ProvenanceEvent]


def get_user_roles_from_request() -> List[str]:
    """Get user roles from request context."""
    # TODO: Integrate with actual authentication
    return ["viewer"]


def require_operator_role(roles: List[str] = Depends(get_user_roles_from_request)):
    """Require operator+ role."""
    if "operator" not in roles and "admin" not in roles:
        raise HTTPException(status_code=403, detail="Operator role required")
    return roles


@router.get("")
async def list_schemas() -> SchemaEndpointResponse:
    """List all registered schema versions and compatibility matrix.
    
    Returns:
    - All registered schemas with versions
    - Compatibility matrix between schemas
    - Validation status per schema
    """
    try:
        version_manager = get_version_manager()
        compatibility_checker = get_compatibility_checker()

        # Collect all registered schemas
        schemas: List[SchemaVersionInfo] = []
        all_versions = version_manager._registered_versions
        for schema_type, versions in sorted(all_versions.items()):
            for version in sorted(
                versions, key=lambda v: (v.major, v.minor, v.patch)
            ):
                metadata = version_manager.get_schema_metadata(schema_type, version)
                if metadata:
                    schemas.append(
                        SchemaVersionInfo(
                            schema_type=schema_type,
                            version=str(version),
                            timestamp_utc=metadata.timestamp_utc,
                            description=metadata.description,
                            governance_approved=metadata.governance_approved,
                        )
                    )

        # Get compatibility matrix
        compat_matrix = compatibility_checker.matrix.get_all_rules()
        compatibility_entries: List[CompatibilityMatrixEntry] = []
        for (schema_a, schema_b), level in sorted(compat_matrix.items()):
            compatibility_entries.append(
                CompatibilityMatrixEntry(
                    schema_a=schema_a,
                    schema_b=schema_b,
                    level=level.value,
                    compatible=(
                        level in (CompatibilityLevel.FULL, CompatibilityLevel.PARTIAL)
                    ),
                )
            )

        return SchemaEndpointResponse(
            schemas=schemas,
            compatibility_matrix=compatibility_entries,
            total_schemas=len(schemas),
            total_compatibility_pairs=len(compatibility_entries),
        )

    except Exception as e:
        logger.error(f"Error listing schemas: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/validate")
async def validate_schema(
    request: SchemaValidateRequest,
    roles: List[str] = Depends(get_user_roles_from_request),
) -> SchemaValidateResponse:
    """Validate a schema with structural, semantic, version, and compatibility checks.
    
    Args:
    - schema_type: Type of schema (scena, persona, registry, etc.)
    - schema_data: Schema data to validate
    - version: Optional version string
    - check_compatibility_with: Optional dict of other schemas to check against
    
    Returns:
    - Complete validation result with all error details
    - Compatibility matrix
    - Duration of validation
    """
    try:
        validator = get_schema_validator()

        # Perform validation
        check_compat = None
        if request.check_compatibility_with:
            check_compat = {}
            for schema_type, version_str in request.check_compatibility_with.items():
                try:
                    check_compat[schema_type] = SchemaVersion.parse(version_str)
                except Exception as e:
                    logger.warning(
                        f"Failed to parse compatibility version {version_str}: {e}"
                    )

        result = validator.validate(
            schema_type=request.schema_type,
            schema_data=request.schema_data,
            version_str=request.version,
            check_compatibility_with=check_compat,
        )

        # Convert errors
        structural_errors = [
            ValidationErrorResponse(**e.to_dict()) for e in result.structural_errors
        ]
        semantic_errors = [
            ValidationErrorResponse(**e.to_dict()) for e in result.semantic_errors
        ]
        version_errors = [
            ValidationErrorResponse(**e.to_dict()) for e in result.version_errors
        ]
        compatibility_errors = [
            ValidationErrorResponse(**e.to_dict())
            for e in result.compatibility_errors
        ]

        return SchemaValidateResponse(
            request_id=result.request_id,
            timestamp_utc=result.timestamp_utc,
            status=result.status.value,
            valid=result.is_valid(),
            error_count=result.error_count(),
            structural_valid=result.structural_valid,
            structural_errors=structural_errors,
            semantic_valid=result.semantic_valid,
            semantic_errors=semantic_errors,
            version_valid=result.version_valid,
            version_errors=version_errors,
            compatibility_valid=result.compatibility_valid,
            compatibility_errors=compatibility_errors,
            version_detected=result.version_detected.to_dict()
            if result.version_detected
            else None,
            compatibility_matrix=result.compatibility_matrix,
            duration_ms=result.duration_ms,
        )

    except Exception as e:
        logger.error(f"Error validating schema: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/provenance")
async def get_schema_provenance(
    schema_type: Optional[str] = None,
    roles: List[str] = Depends(get_user_roles_from_request),
) -> ProvenanceResponse:
    """Get schema provenance chain (validation history).
    
    Returns:
    - Schema validation history
    - Version negotiation history
    - Compatibility decision history
    """
    try:
        validator = get_schema_validator()
        version_manager = get_version_manager()
        compatibility_checker = get_compatibility_checker()

        # Collect all provenance events
        events: List[ProvenanceEvent] = []

        # Add validation history as provenance
        validation_history = validator.get_validation_history(schema_type)
        for result in validation_history:
            events.append(
                ProvenanceEvent(
                    timestamp_utc=result.timestamp_utc,
                    event_type="schema_validation",
                    schema_type=result.schema_type,
                    version=str(result.version_detected) if result.version_detected else "unknown",
                    actor="system",
                    details={
                        "request_id": result.request_id,
                        "status": result.status.value,
                        "valid": result.is_valid(),
                    },
                )
            )

        # Add version negotiation history
        negotiation_history = version_manager.get_negotiation_history(schema_type)
        for record in negotiation_history:
            events.append(
                ProvenanceEvent(
                    timestamp_utc=record.timestamp_utc,
                    event_type="version_negotiation",
                    schema_type="multi",
                    version=record.negotiated_version,
                    actor=record.component_a,
                    details={
                        "component_a": record.component_a,
                        "version_a": record.component_a_version,
                        "component_b": record.component_b,
                        "version_b": record.component_b_version,
                        "success": record.success,
                    },
                )
            )

        # Add compatibility decision history
        compatibility_decisions = compatibility_checker.get_decision_history(
            schema_type
        )
        for decision in compatibility_decisions:
            events.append(
                ProvenanceEvent(
                    timestamp_utc=decision.timestamp_utc,
                    event_type="compatibility_check",
                    schema_type=f"{decision.schema_type_a}:{decision.schema_type_b}",
                    version=f"{decision.version_a}:{decision.version_b}",
                    actor="system",
                    details={
                        "level": decision.level.value,
                        "compatible": decision.level
                        in (CompatibilityLevel.FULL, CompatibilityLevel.PARTIAL),
                        "reason": decision.reason,
                    },
                )
            )

        # Sort by timestamp
        events = sorted(events, key=lambda e: e.timestamp_utc)

        return ProvenanceResponse(
            request_id=f"provenance_{int(datetime.utcnow().timestamp() * 1000)}",
            timestamp_utc=datetime.utcnow().isoformat() + "Z",
            schema_type=schema_type or "all",
            event_count=len(events),
            events=events,
        )

    except Exception as e:
        logger.error(f"Error retrieving schema provenance: {e}")
        raise HTTPException(status_code=500, detail=str(e))
