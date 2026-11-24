"""Plugin Metadata schema definitions.

Defines Plugin schema with:
- Plugin metadata structural schema
- Plugin metadata semantic schema
- Plugin metadata versioning
- Plugin metadata compatibility matrix
- Plugin metadata routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


PLUGIN_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


@dataclass(frozen=True)
class PluginSchema:
    """Complete Plugin Metadata schema."""
    version: SchemaVersion
    name: str
    plugin_type: str
    capabilities: List[str]
    required_versions: Dict[str, str]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "name": self.name,
            "plugin_type": self.plugin_type,
            "capabilities": sorted(self.capabilities),
            "required_versions": dict(sorted(self.required_versions.items())),
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_plugin_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Plugin."""
    return SchemaMetadata.create(
        schema_type="plugin",
        version=PLUGIN_SCHEMA_VERSION,
        schema_definition={
            "type": "plugin_metadata",
            "name": "string",
            "plugin_type": "string",
            "capabilities": "list[string]",
            "required_versions": "dict[string, string]",
        },
        compatibility_matrix={
            "registry": "1.0.0",
            "governance": "1.0.0",
        },
        description="Plugin metadata schema with versioning",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
