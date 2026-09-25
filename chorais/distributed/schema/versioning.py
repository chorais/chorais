"""Schema version management and negotiation.

Provides:
- SchemaVersionManager: Manage schema versions and compatibility
- Version negotiation between distributed components
- Version provenance tracking
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple
import json
import logging
from datetime import datetime

from chorais.distributed.schema.base import (
    SchemaVersion,
    SchemaMetadata,
    VersionSchemaError,
    DeterministicEncoder,
)


logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class VersionNegotiationRecord:
    """Record of a version negotiation between components."""

    timestamp_utc: str
    component_a: str
    component_a_version: str
    component_b: str
    component_b_version: str
    negotiated_version: str
    negotiation_method: str  # "max_compatible", "downgrade", "error"
    success: bool
    error_message: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "timestamp_utc": self.timestamp_utc,
            "component_a": self.component_a,
            "component_a_version": self.component_a_version,
            "component_b": self.component_b,
            "component_b_version": self.component_b_version,
            "negotiated_version": self.negotiated_version,
            "negotiation_method": self.negotiation_method,
            "success": self.success,
            "error_message": self.error_message,
        }


class SchemaVersionManager:
    """Manages schema versions and compatibility negotiation.
    
    Ensures deterministic version resolution across distributed components.
    """

    def __init__(self):
        """Initialize version manager."""
        # schema_type -> List[SchemaVersion] (sorted)
        self._registered_versions: Dict[str, List[SchemaVersion]] = {}
        # schema_type -> SchemaMetadata
        self._schema_metadata: Dict[str, SchemaMetadata] = {}
        # Negotiation history
        self._negotiation_history: List[VersionNegotiationRecord] = []

    def register_schema(self, metadata: SchemaMetadata) -> None:
        """Register a schema version."""
        schema_type = metadata.schema_type
        if schema_type not in self._registered_versions:
            self._registered_versions[schema_type] = []

        # Add version if not already present
        if metadata.version not in self._registered_versions[schema_type]:
            versions = self._registered_versions[schema_type]
            versions.append(metadata.version)
            versions.sort(
                key=lambda v: (v.major, v.minor, v.patch)
            )  # Sort ascending

        # Store metadata
        self._schema_metadata[f"{schema_type}@{metadata.version}"] = metadata

    def get_schema_metadata(
        self, schema_type: str, version: SchemaVersion
    ) -> Optional[SchemaMetadata]:
        """Get metadata for a specific schema version."""
        key = f"{schema_type}@{version}"
        return self._schema_metadata.get(key)

    def get_latest_version(self, schema_type: str) -> Optional[SchemaVersion]:
        """Get the latest registered version of a schema type."""
        versions = self._registered_versions.get(schema_type, [])
        return versions[-1] if versions else None

    def get_compatible_versions(
        self, schema_type: str, version: SchemaVersion
    ) -> List[SchemaVersion]:
        """Get all versions compatible with given version (same major)."""
        versions = self._registered_versions.get(schema_type, [])
        return [v for v in versions if v.major == version.major]

    def negotiate_versions(
        self,
        component_a: str,
        version_a: SchemaVersion,
        component_b: str,
        version_b: SchemaVersion,
        schema_type: str,
    ) -> Tuple[SchemaVersion, bool, Optional[str]]:
        """Negotiate compatible version between two components.
        
        Returns:
            (negotiated_version, success, error_message)
        """
        # Check if versions are compatible (same major)
        if version_a.major != version_b.major:
            error_msg = f"Incompatible {schema_type} versions: {version_a} vs {version_b}"
            self._record_negotiation(
                component_a,
                str(version_a),
                component_b,
                str(version_b),
                schema_type,
                SchemaVersion(0, 0, 0),
                "error",
                False,
                error_msg,
            )
            return SchemaVersion(0, 0, 0), False, error_msg

        # Choose max version (newer is preferred)
        negotiated = version_a if version_a.is_newer_than(version_b) else version_b

        self._record_negotiation(
            component_a,
            str(version_a),
            component_b,
            str(version_b),
            schema_type,
            negotiated,
            "max_compatible",
            True,
            None,
        )

        return negotiated, True, None

    def _record_negotiation(
        self,
        component_a: str,
        version_a: str,
        component_b: str,
        version_b: str,
        schema_type: str,
        negotiated_version: SchemaVersion,
        method: str,
        success: bool,
        error_msg: Optional[str],
    ) -> None:
        """Record a version negotiation."""
        record = VersionNegotiationRecord(
            timestamp_utc=datetime.utcnow().isoformat() + "Z",
            component_a=component_a,
            component_a_version=version_a,
            component_b=component_b,
            component_b_version=version_b,
            negotiated_version=str(negotiated_version),
            negotiation_method=method,
            success=success,
            error_message=error_msg,
        )
        self._negotiation_history.append(record)

    def get_negotiation_history(
        self, schema_type: Optional[str] = None
    ) -> List[VersionNegotiationRecord]:
        """Get version negotiation history, optionally filtered by schema type."""
        if schema_type:
            return [
                r
                for r in self._negotiation_history
                if schema_type in r.negotiated_version
            ]
        return list(self._negotiation_history)

    def reset(self) -> None:
        """Reset all version data (for testing)."""
        self._registered_versions.clear()
        self._schema_metadata.clear()
        self._negotiation_history.clear()


# Global singleton instance
_version_manager: Optional[SchemaVersionManager] = None


def get_version_manager() -> SchemaVersionManager:
    """Get or create global version manager singleton."""
    global _version_manager
    if _version_manager is None:
        _version_manager = SchemaVersionManager()
    return _version_manager


def reset_version_manager() -> None:
    """Reset global version manager (for testing)."""
    global _version_manager
    if _version_manager:
        _version_manager.reset()
    _version_manager = None
