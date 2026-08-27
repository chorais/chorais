"""Capability schema definitions.

Defines Capability schema with:
- Structural schema
- Semantic schema
- Versioning
- Compatibility matrix
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


CAPABILITY_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


@dataclass(frozen=True)
class CapabilitySchema:
    """Complete Capability schema."""
    version: SchemaVersion
    name: str
    signature: str
    parameters: Dict[str, str]
    returns: str
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "name": self.name,
            "signature": self.signature,
            "parameters": dict(sorted(self.parameters.items())),
            "returns": self.returns,
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_capability_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Capability."""
    return SchemaMetadata.create(
        schema_type="capability",
        version=CAPABILITY_SCHEMA_VERSION,
        schema_definition={
            "type": "capability",
            "name": "string",
            "signature": "string",
            "parameters": "dict[string, string]",
            "returns": "string",
        },
        compatibility_matrix={
            "scena": "1.0.0",
            "persona": "1.0.0",
            "registry": "1.0.0",
        },
        description="Capability schema with signature and parameters",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
