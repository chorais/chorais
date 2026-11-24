"""Provenance schema definitions and validation.

Defines Provenance schema with:
- Event schema
- Chain schema
- Replay schema
- Integrity schema
- Versioning
- Compatibility matrix
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


# Provenance schema version
PROVENANCE_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class ProvenanceEventType(Enum):
    """Types of provenance events."""
    CREATED = "created"
    MODIFIED = "modified"
    ACCESSED = "accessed"
    REPLAYED = "replayed"
    VALIDATED = "validated"
    APPROVED = "approved"
    DENIED = "denied"


@dataclass(frozen=True)
class ProvenanceEvent:
    """Single provenance event."""
    event_id: str
    event_type: ProvenanceEventType
    timestamp_utc: str
    actor: str
    resource_id: str
    details: Dict[str, Any]


@dataclass(frozen=True)
class ProvenanceSchema:
    """Complete Provenance schema."""
    version: SchemaVersion
    events: List[ProvenanceEvent]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "events": [
                {
                    "event_id": e.event_id,
                    "event_type": e.event_type.value,
                    "timestamp_utc": e.timestamp_utc,
                    "actor": e.actor,
                    "resource_id": e.resource_id,
                    "details": e.details,
                }
                for e in sorted(self.events, key=lambda e: e.timestamp_utc)
            ],
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_provenance_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Provenance."""
    return SchemaMetadata.create(
        schema_type="provenance",
        version=PROVENANCE_SCHEMA_VERSION,
        schema_definition={
            "type": "provenance",
            "events": "list[provenance_event]",
            "metadata": "dict[string, any]",
        },
        compatibility_matrix={
            "scena": "1.0.0",
            "persona": "1.0.0",
            "registry": "1.0.0",
            "governance": "1.0.0",
        },
        description="Provenance schema with immutable event chain",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
