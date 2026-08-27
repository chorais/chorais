"""Safety Posture schema definitions.

Defines Posture schema with:
- Structural schema
- Semantic schema
- Versioning
- Compatibility matrix
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


POSTURE_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class SafetyLevel(Enum):
    """Safety levels for posture."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class PostureSchema:
    """Complete Posture schema."""
    version: SchemaVersion
    node_id: str
    safety_level: SafetyLevel
    constraints: Dict[str, Any]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "node_id": self.node_id,
            "safety_level": self.safety_level.value,
            "constraints": self.constraints,
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_posture_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Posture."""
    return SchemaMetadata.create(
        schema_type="posture",
        version=POSTURE_SCHEMA_VERSION,
        schema_definition={
            "type": "posture",
            "node_id": "string",
            "safety_level": "safety_level_enum",
            "constraints": "dict[string, any]",
        },
        compatibility_matrix={
            "registry": "1.0.0",
            "governance": "1.0.0",
        },
        description="Posture schema with safety levels",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
