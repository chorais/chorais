"""Base schema classes and utilities.

Provides:
- SchemaError: Exception hierarchy for schema validation failures
- SchemaVersion: Semantic version representation with compatibility
- SchemaMetadata: Metadata about schema (version, timestamp, hash)
- DeterministicEncoder: JSON encoder ensuring reproducible ordering
"""

from dataclasses import dataclass, asdict
from enum import Enum
import hashlib
import json
import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple


class SchemaError(Exception):
    """Base schema validation error."""

    def __init__(
        self,
        code: str,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.code = code
        self.message = message
        self.details = details or {}
        super().__init__(f"[{code}] {message}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict representation."""
        return {
            "code": self.code,
            "message": self.message,
            "details": self.details,
        }


class StructuralSchemaError(SchemaError):
    """Raised when schema structure validation fails."""

    pass


class SemanticSchemaError(SchemaError):
    """Raised when schema semantic validation fails."""

    pass


class VersionSchemaError(SchemaError):
    """Raised when schema version validation fails."""

    pass


class CompatibilitySchemaError(SchemaError):
    """Raised when schema compatibility check fails."""

    pass


class DeterministicEncoder(json.JSONEncoder):
    """JSON encoder that ensures reproducible output with sorted keys."""

    def encode(self, o: Any) -> str:
        """Encode with sorted keys for reproducibility."""
        if isinstance(o, dict):
            o = {k: self.default(v) if not isinstance(v, (dict, list, str, int, float, bool, type(None))) else v for k, v in sorted(o.items())}
        return super().encode(o)

    def iterencode(self, o: Any, _one_shot: bool = False):
        """Override to sort keys during iteration."""
        for chunk in super().iterencode(o, _one_shot):
            yield chunk


@dataclass(frozen=True)
class SchemaVersion:
    """Semantic version representation (major.minor.patch)."""

    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, version_str: str) -> "SchemaVersion":
        """Parse semantic version string."""
        # Validate format: X.Y.Z or vX.Y.Z
        match = re.match(r"^v?(\d+)\.(\d+)\.(\d+)$", version_str.strip())
        if not match:
            raise VersionSchemaError(
                code="invalid_version_format",
                message=f"Invalid version format: {version_str}",
                details={"expected": "X.Y.Z or vX.Y.Z", "received": version_str},
            )
        return cls(
            major=int(match.group(1)),
            minor=int(match.group(2)),
            patch=int(match.group(3)),
        )

    def __str__(self) -> str:
        """Return standard semantic version string."""
        return f"{self.major}.{self.minor}.{self.patch}"

    def is_compatible_with(self, other: "SchemaVersion") -> bool:
        """Check if this version is compatible with another (same major version)."""
        return self.major == other.major

    def is_newer_than(self, other: "SchemaVersion") -> bool:
        """Check if this version is newer than another."""
        return (self.major, self.minor, self.patch) > (
            other.major,
            other.minor,
            other.patch,
        )

    def __lt__(self, other: "SchemaVersion") -> bool:
        """Semver-aligned ordering on (major, minor, patch)."""
        return (self.major, self.minor, self.patch) < (
            other.major,
            other.minor,
            other.patch,
        )

    def __le__(self, other: "SchemaVersion") -> bool:
        return (self.major, self.minor, self.patch) <= (
            other.major,
            other.minor,
            other.patch,
        )

    def __gt__(self, other: "SchemaVersion") -> bool:
        return (self.major, self.minor, self.patch) > (
            other.major,
            other.minor,
            other.patch,
        )

    def __ge__(self, other: "SchemaVersion") -> bool:
        return (self.major, self.minor, self.patch) >= (
            other.major,
            other.minor,
            other.patch,
        )

    def to_dict(self) -> Dict[str, int]:
        """Convert to deterministic dict."""
        return {"major": self.major, "minor": self.minor, "patch": self.patch}


@dataclass(frozen=True)
class SchemaMetadata:
    """Metadata about a schema version."""

    schema_type: str  # e.g., "scena", "persona", "registry"
    version: SchemaVersion
    timestamp_utc: str  # ISO format UTC datetime
    integrity_hash: str  # SHA-256 of schema definition
    compatibility_matrix: Dict[str, str]  # schema_type -> min_version
    description: str
    governance_approved: bool
    provenance_origin: Optional[str] = None  # Which component defined this

    @classmethod
    def create(
        cls,
        schema_type: str,
        version: SchemaVersion,
        schema_definition: Dict[str, Any],
        compatibility_matrix: Optional[Dict[str, str]] = None,
        description: str = "",
        governance_approved: bool = False,
        provenance_origin: Optional[str] = None,
    ) -> "SchemaMetadata":
        """Create schema metadata with computed integrity hash."""
        # Compute deterministic hash of schema definition
        schema_json = json.dumps(
            schema_definition, sort_keys=True, cls=DeterministicEncoder
        )
        integrity_hash = hashlib.sha256(schema_json.encode()).hexdigest()

        return cls(
            schema_type=schema_type,
            version=version,
            timestamp_utc=datetime.utcnow().isoformat() + "Z",
            integrity_hash=integrity_hash,
            compatibility_matrix=compatibility_matrix or {},
            description=description,
            governance_approved=governance_approved,
            provenance_origin=provenance_origin,
        )

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "schema_type": self.schema_type,
            "version": self.version.to_dict(),
            "timestamp_utc": self.timestamp_utc,
            "integrity_hash": self.integrity_hash,
            "compatibility_matrix": dict(
                sorted(self.compatibility_matrix.items())
            ),
            "description": self.description,
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }

    def get_integrity_hash(self) -> str:
        """Return SHA-256 hash of this metadata (for audit trail)."""
        metadata_json = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(metadata_json.encode()).hexdigest()


@dataclass(frozen=True)
class ValidationError:
    """Single validation error with structured details."""

    error_type: str  # "structural", "semantic", "version", "compatibility"
    code: str  # Error code
    message: str  # Human-readable message
    path: str  # JSON path where error occurred (e.g., "$.nodes[0].capabilities")
    details: Dict[str, Any]  # Additional error details

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "error_type": self.error_type,
            "code": self.code,
            "message": self.message,
            "path": self.path,
            "details": self.details,
        }
