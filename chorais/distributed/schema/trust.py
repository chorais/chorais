"""Trust-Rank schema definitions.

Defines Trust schema with:
- Structural schema
- Semantic schema
- Versioning
- Compatibility matrix
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, Optional

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


TRUST_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


@dataclass(frozen=True)
class TrustSchema:
    """Complete Trust-Rank schema."""
    version: SchemaVersion
    node_id: str
    trust_score: float  # 0.0 to 1.0
    evidence: Dict[str, Any]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "node_id": self.node_id,
            "trust_score": self.trust_score,
            "evidence": self.evidence,
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_trust_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Trust-Rank."""
    return SchemaMetadata.create(
        schema_type="trust",
        version=TRUST_SCHEMA_VERSION,
        schema_definition={
            "type": "trust",
            "node_id": "string",
            "trust_score": "float[0.0-1.0]",
            "evidence": "dict[string, any]",
        },
        compatibility_matrix={
            "registry": "1.0.0",
            "provenance": "1.0.0",
        },
        description="Trust-Rank schema with evidence",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
