"""Distributed Schema Enforcement Framework.

Provides deterministic, reproducible schema validation across all distributed components:
- Scena IR, Persona, Registry, Governance, Provenance
- Capability, Safety Posture, Trust-Rank, RBAC, Plugin metadata, Audit

All schema operations are:
- Deterministic (reproducible hashes, sort_keys=True on JSON)
- Version-aware (semantic versioning with compatibility matrix)
- Governance-integrated (governance approval, provenance tracking)
- RBAC-integrated (role-based validation and filtering)
- Audit-integrated (schema validation events logged)
"""

from chorais.distributed.schema.base import (
    SchemaError,
    SchemaVersion,
    SchemaMetadata,
    DeterministicEncoder,
)
from chorais.distributed.schema.validator import (
    SchemaValidator,
    ValidationResult,
    get_schema_validator,
    reset_schema_validator,
)
from chorais.distributed.schema.versioning import (
    SchemaVersionManager,
    get_version_manager,
    reset_version_manager,
)
from chorais.distributed.schema.compatibility import (
    CompatibilityMatrix,
    CompatibilityChecker,
    get_compatibility_checker,
    reset_compatibility_checker,
)
from chorais.distributed.schema.envelope_versioning import (
    VersionStatus,
    EnvelopeVersion,
    VersionRegistry,
    VersionNegotiator,
    get_version_registry,
    get_version_negotiator,
    register_envelope_version,
    parse_versioned_envelope_name,
    resolve_envelope_version,
    negotiate_envelope_version,
)

__all__ = [
    # Base
    "SchemaError",
    "SchemaVersion",
    "SchemaMetadata",
    "DeterministicEncoder",
    # Validator
    "SchemaValidator",
    "ValidationResult",
    "get_schema_validator",
    "reset_schema_validator",
    # Versioning
    "SchemaVersionManager",
    "get_version_manager",
    "reset_version_manager",
    # Compatibility
    "CompatibilityMatrix",
    "CompatibilityChecker",
    "get_compatibility_checker",
    "reset_compatibility_checker",
    # Envelope Versioning (Phase 8)
    "VersionStatus",
    "EnvelopeVersion",
    "VersionRegistry",
    "VersionNegotiator",
    "get_version_registry",
    "get_version_negotiator",
    "register_envelope_version",
    "parse_versioned_envelope_name",
    "resolve_envelope_version",
    "negotiate_envelope_version",
]
