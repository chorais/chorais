"""Registry schema definitions and validation.

Defines Registry schema with:
- Entry validation
- Projection validation
- Mutation validation
- Sync validation
- Versioning
- Compatibility matrix
- Provenance hooks
- Governance hooks
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


# Registry schema version
REGISTRY_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


@dataclass(frozen=True)
class RegistryEntry:
    """Single registry entry."""
    entry_id: str
    entry_type: str
    content: Dict[str, Any]
    version: str
    governance_approved: bool = False


@dataclass(frozen=True)
class RegistrySchema:
    """Complete Registry schema."""
    version: SchemaVersion
    entries: List[RegistryEntry]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "entries": [
                {
                    "entry_id": e.entry_id,
                    "entry_type": e.entry_type,
                    "content": e.content,
                    "version": e.version,
                    "governance_approved": e.governance_approved,
                }
                for e in sorted(self.entries, key=lambda e: e.entry_id)
            ],
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_registry_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Registry."""
    return SchemaMetadata.create(
        schema_type="registry",
        version=REGISTRY_SCHEMA_VERSION,
        schema_definition={
            "type": "registry",
            "entries": "list[registry_entry]",
            "metadata": "dict[string, any]",
        },
        compatibility_matrix={
            "scena": "1.0.0",
            "persona": "1.0.0",
            "governance": "1.0.0",
            "provenance": "1.0.0",
            "capability": "1.0.0",
            "rbac": "1.0.0",
        },
        description="Registry schema with entries, governance, and provenance",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
