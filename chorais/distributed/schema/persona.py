"""Persona schema definitions and validation.

Defines Persona schema with:
- Structural validation
- Semantic validation
- Versioning
- Compatibility matrix
- Provenance hooks
- Governance hooks
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


# Persona schema version
PERSONA_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class PersonaRole(Enum):
    """Role types for personas."""
    INITIATOR = "initiator"
    RESPONDER = "responder"
    OBSERVER = "observer"
    COORDINATOR = "coordinator"


@dataclass(frozen=True)
class PersonaCapability:
    """A capability offered by a persona."""
    name: str
    version: str
    signature: str
    governance_approved: bool = False


@dataclass(frozen=True)
class PersonaSchema:
    """Complete Persona schema."""
    version: SchemaVersion
    name: str
    role: PersonaRole
    capabilities: List[PersonaCapability]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "name": self.name,
            "role": self.role.value,
            "capabilities": [
                {
                    "name": c.name,
                    "version": c.version,
                    "signature": c.signature,
                    "governance_approved": c.governance_approved,
                }
                for c in sorted(self.capabilities, key=lambda c: c.name)
            ],
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_persona_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Persona."""
    return SchemaMetadata.create(
        schema_type="persona",
        version=PERSONA_SCHEMA_VERSION,
        schema_definition={
            "type": "persona",
            "name": "string",
            "role": "persona_role_enum",
            "capabilities": "list[capability]",
            "metadata": "dict[string, any]",
        },
        compatibility_matrix={
            "scena": "1.0.0",
            "registry": "1.0.0",
            "governance": "1.0.0",
            "provenance": "1.0.0",
        },
        description="Persona schema with role, capabilities, governance, and provenance",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
